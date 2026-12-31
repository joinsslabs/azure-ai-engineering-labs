import json
from types import SimpleNamespace as NS

import httpx
import pytest
from fastapi.testclient import TestClient

from azure_ai_labs import evaluation
from azure_ai_labs.agent import hr_tools, run_agent
from azure_ai_labs.api import create_app
from azure_ai_labs.chunking import chunk_markdown
from azure_ai_labs.config import Settings
from azure_ai_labs.ingest import delete_stale, embed, load_chunks, to_documents
from azure_ai_labs.rag import NOT_FOUND, Answer, ModelAnswer, RagPipeline
from azure_ai_labs.retrieval import Passage, Retriever
from azure_ai_labs.safety import PromptAttackDetected, PromptShield
from azure_ai_labs.search_index import EMBEDDING_DIMENSIONS, build_index

SETTINGS = Settings(foundry_resource="demo", foundry_project="proj")
PASSAGE = Passage("leave.md", "Leave", "25 days", 1.0)


class FakeOpenAI:
    """Returns queued responses and records requests."""

    def __init__(self, *responses):
        self.queue = list(responses)
        self.requests = []
        self.responses = NS(create=self._next, parse=self._next)
        self.embeddings = NS(create=self._embed)

    def _next(self, **kwargs):
        self.requests.append(kwargs)
        return self.queue.pop(0)

    def _embed(self, model, input):
        return NS(data=[NS(embedding=[float(len(t))]) for t in input])


def parsed(value):
    return NS(output_parsed=value, usage=None, status="completed")


def pipeline(answer, passages=(PASSAGE,), shield=None):
    retriever = NS(retrieve=lambda question: list(passages))
    return RagPipeline(SETTINGS, FakeOpenAI(parsed(answer)), retriever, shield)


# --- chunking and ingestion ---


def test_chunks_keep_heading_path_and_limit():
    text = "# A\n\n## B\n" + "word " * 100 + "\n\n# C\nend"
    chunks = chunk_markdown(text, "x.md", max_chars=120)
    assert chunks[0].heading == "A > B"
    assert chunks[-1].heading == "C"
    assert all(len(c.content) <= 120 for c in chunks)
    assert " ".join(c.content for c in chunks[:-1]).split() == ["word"] * 100


def test_chunk_ids_are_unique_and_stable():
    first = chunk_markdown("# A\none\n# A\none", "x.md")
    assert len({c.id for c in first}) == 2
    assert first == chunk_markdown("# A\none\n# A\none", "x.md")


def test_unbroken_text_is_split():
    chunks = chunk_markdown("x" * 250, "x.md", max_chars=100)
    assert [len(c.content) for c in chunks] == [100, 100, 50]


def test_embed_batches_and_documents_align(tmp_path):
    (tmp_path / "a.md").write_text("# T\nhello")
    chunks = load_chunks(tmp_path)
    vectors = embed(FakeOpenAI(), "embedding", ["a", "bb", "ccc"], batch_size=2)
    assert vectors == [[1.0], [2.0], [3.0]]
    assert to_documents(chunks, [[1.0]])[0]["heading"] == "T"


def test_stale_chunks_are_deleted():
    deleted = []

    def delete_documents(documents):
        deleted.extend(documents)
        return [NS(succeeded=True, key=d["id"]) for d in documents]

    search = NS(search=lambda **_: [{"id": "a"}, {"id": "b"}], delete_documents=delete_documents)
    assert delete_stale(search, {"a"}) == 1
    assert deleted == [{"id": "b"}]


def test_index_definition_serializes():
    body = build_index("policies").as_dict()
    fields = {f["name"]: f for f in body["fields"]}
    assert fields["id"]["key"] is True
    assert fields["embedding"]["dimensions"] == EMBEDDING_DIMENSIONS
    assert fields["embedding"]["vectorSearchProfile"] == "default"


# --- retrieval ---


@pytest.mark.parametrize(
    ("mode", "text", "vector", "semantic"),
    [
        ("keyword", True, False, False),
        ("vector", False, True, False),
        ("hybrid", True, True, False),
        ("semantic", True, True, True),
    ],
)
def test_retrieval_modes(mode, text, vector, semantic):
    sent = {}

    def search(**kwargs):
        sent.update(kwargs)
        return [{"source": "s", "heading": None, "content": "c", "@search.score": 0.5}]

    passages = Retriever(SETTINGS, FakeOpenAI(), NS(search=search)).retrieve("q", mode)
    assert ("search_text" in sent, "vector_queries" in sent, "query_type" in sent) == (
        text,
        vector,
        semantic,
    )
    assert passages == [Passage("s", "", "c", 0.5)]
    if vector:
        body = sent["vector_queries"][0].as_dict()
        assert (body["kind"], body["k"], body["fields"]) == ("vector", 50, "embedding")


# --- RAG ---


def test_invalid_citations_are_dropped():
    answer = pipeline(ModelAnswer(answerable=True, answer="25", citations=[1, 7, 1, 0])).ask("q")
    assert answer.citations == [PASSAGE]


def test_answer_without_valid_citation_is_not_returned():
    answer = pipeline(ModelAnswer(answerable=True, answer="made up", citations=[9])).ask("q")
    assert (answer.text, answer.answerable) == (NOT_FOUND, False)


def test_no_passages_skips_the_model():
    assert not pipeline(None, passages=()).ask("q").answerable


# --- safety ---


def shield_with(handler):
    credential = NS(get_token=lambda scope: NS(token="t"))
    return PromptShield(
        "https://x", credential, httpx.Client(transport=httpx.MockTransport(handler))
    )


def shield_reply(user=False, document=False):
    body = {
        "userPromptAnalysis": {"attackDetected": user},
        "documentsAnalysis": [{"attackDetected": document}],
    }
    return lambda request: httpx.Response(200, json=body)


@pytest.mark.parametrize("flags", [{"user": True}, {"document": True}])
def test_shield_blocks(flags):
    with pytest.raises(PromptAttackDetected):
        shield_with(shield_reply(**flags)).check("q", ["d"])


def test_shield_fails_closed():
    with pytest.raises(httpx.HTTPStatusError):
        shield_with(lambda request: httpx.Response(500)).check("q", ["d"])


def test_shield_batches_within_service_limits():
    seen = []

    def handler(request):
        seen.append(json.loads(request.content)["documents"])
        return shield_reply()(request)

    shield_with(handler).check("q", ["a" * 25_000] + ["b"] * 7)
    assert all(len(b) <= 5 and sum(map(len, b)) <= 10_000 for b in seen)
    assert "".join(d for b in seen for d in b) == "a" * 25_000 + "b" * 7


# --- agent ---


def call(name, arguments="{}"):
    return NS(output=[NS(type="function_call", name=name, arguments=arguments, call_id="c1")])


def final(text):
    return NS(output=[NS(type="message")], output_text=text)


def tool_output(client):
    return json.loads(client.requests[-1]["input"][-1]["output"])


def test_agent_uses_signed_in_employee():
    client = FakeOpenAI(call("get_leave_balance"), final("12 days"))
    assert run_agent(client, "chat", "?", hr_tools("E-1001"), lambda *_: False) == "12 days"
    assert tool_output(client) == {"days_remaining": 12}


def test_agent_cannot_choose_another_employee():
    client = FakeOpenAI(call("get_leave_balance", '{"employee_id": "E-1002"}'), final("no"))
    run_agent(client, "chat", "?", hr_tools("E-1001"), lambda *_: True)
    assert "error" in tool_output(client)


@pytest.mark.parametrize("approved", [True, False])
def test_write_tool_needs_approval(approved):
    client = FakeOpenAI(call("create_ticket", '{"summary": "s"}'), final("done"))
    run_agent(client, "chat", "?", hr_tools("E-1001"), lambda *_: approved)
    assert ("ticket_id" in tool_output(client)) is approved


def test_agent_stops_at_step_limit():
    client = FakeOpenAI(*[call("nope")] * 3)
    with pytest.raises(RuntimeError):
        run_agent(client, "chat", "?", [], lambda *_: True, max_steps=3)


# --- evaluation ---


def test_scoring_and_gate():
    good = Answer("You get 25 days.", True, [PASSAGE], [PASSAGE])
    none = Answer(NOT_FOUND, False, [], [PASSAGE])
    known = {"question": "q", "answerable": True, "source": "leave.md", "facts": ["25", "March"]}
    unknown = {"question": "q", "answerable": False}
    rows = [
        evaluation.score_case(known, good, lambda a: True),
        evaluation.score_case(unknown, none, lambda a: pytest.fail("nothing to judge")),
    ]
    summary = evaluation.summarize(rows)
    assert summary == {
        "retrieval_hit": 1.0,
        "fact_match": 0.5,
        "abstention": 1.0,
        "groundedness": 1.0,
    }
    assert evaluation.failures(summary, {"fact_match": 0.8}) == ["fact_match: 0.50 is below 0.80"]
    assert evaluation.failures(summary, {"abstention": 1.0}) == []


def test_golden_facts_appear_in_their_source():
    for line in evaluation.DATASET.read_text().splitlines():
        case = json.loads(line)
        if case["answerable"]:
            text = (evaluation.DATASET.parent.parent / "policies" / case["source"]).read_text()
            assert all(fact.lower() in text.lower() for fact in case["facts"]), case


# --- API ---


def test_api_answers_and_validates():
    app = create_app(pipeline(ModelAnswer(answerable=True, answer="25 days", citations=[1])))
    client = TestClient(app)
    body = client.post("/ask", json={"question": "How much leave?"}).json()
    assert body["citations"] == [{"source": "leave.md", "heading": "Leave"}]
    assert client.post("/ask", json={"question": ""}).status_code == 422
    assert client.get("/healthz").json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("error", "status"), [(PromptAttackDetected("question"), 400), (RuntimeError("secret"), 503)]
)
def test_api_errors_do_not_leak(error, status):
    def ask(question):
        raise error

    response = TestClient(create_app(NS(ask=ask))).post("/ask", json={"question": "hello"})
    assert response.status_code == status
    assert "secret" not in response.text


def test_endpoints():
    assert SETTINGS.openai_base_url == "https://demo.openai.azure.com/openai/v1/"
    assert SETTINGS.project_endpoint.endswith("/api/projects/proj")
