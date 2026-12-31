"""Prompt Shields: detect direct and indirect prompt injection."""

import httpx

SCOPE = "https://cognitiveservices.azure.com/.default"
MAX_TOTAL_CHARS = 10_000
MAX_DOCUMENTS = 5


class PromptAttackDetected(Exception):
    def __init__(self, where: str):
        super().__init__(f"Possible prompt attack in the {where}")
        self.where = where


class PromptShield:
    def __init__(self, endpoint: str, credential, http: httpx.Client | None = None):
        self._url = f"{endpoint}/contentsafety/text:shieldPrompt"
        self._credential = credential
        self._http = http or httpx.Client(timeout=10)

    def check(self, question: str, documents: list[str]) -> None:
        """Raise if an attack is found. Errors propagate: an unchecked prompt must not pass."""
        batches = self._batches(documents) or [[]]
        for batch in batches:
            self._check_batch(question, batch)

    @staticmethod
    def _batches(documents: list[str]) -> list[list[str]]:
        """The service takes at most 5 documents and 10,000 characters per call."""
        pieces = [
            d[i : i + MAX_TOTAL_CHARS] for d in documents for i in range(0, len(d), MAX_TOTAL_CHARS)
        ]
        batches: list[list[str]] = []
        for piece in pieces:
            if (
                batches
                and len(batches[-1]) < MAX_DOCUMENTS
                and sum(map(len, batches[-1])) + len(piece) <= MAX_TOTAL_CHARS
            ):
                batches[-1].append(piece)
            else:
                batches.append([piece])
        return batches

    def _check_batch(self, question: str, documents: list[str]) -> None:
        token = self._credential.get_token(SCOPE).token
        response = self._http.post(
            self._url,
            params={"api-version": "2024-09-01"},
            headers={"Authorization": f"Bearer {token}"},
            json={"userPrompt": question, "documents": documents},
        )
        response.raise_for_status()
        body = response.json()
        if body["userPromptAnalysis"]["attackDetected"]:
            raise PromptAttackDetected("question")
        if any(d["attackDetected"] for d in body.get("documentsAnalysis") or []):
            raise PromptAttackDetected("retrieved documents")
