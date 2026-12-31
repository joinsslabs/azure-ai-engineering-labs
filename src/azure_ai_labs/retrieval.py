"""Keyword, vector and hybrid retrieval over the same index."""

from dataclasses import dataclass
from typing import Literal

from azure.search.documents.models import VectorizedQuery

from .config import Settings

Mode = Literal["keyword", "vector", "hybrid", "semantic"]


@dataclass(frozen=True)
class Passage:
    source: str
    heading: str
    content: str
    score: float


class Retriever:
    def __init__(self, settings: Settings, openai, search):
        self._settings = settings
        self._openai = openai
        self._search = search

    def retrieve(self, question: str, mode: Mode = "semantic", top: int = 5) -> list[Passage]:
        kwargs: dict = {"top": top, "select": ["source", "heading", "content"]}
        if mode != "vector":
            kwargs["search_text"] = question
        if mode != "keyword":
            result = self._openai.embeddings.create(
                model=self._settings.embedding_deployment, input=[question]
            )
            kwargs["vector_queries"] = [
                VectorizedQuery(
                    vector=result.data[0].embedding,
                    k_nearest_neighbors=50,
                    fields="embedding",
                )
            ]
        if mode == "semantic":
            kwargs["query_type"] = "semantic"
            kwargs["semantic_configuration_name"] = "default"
        return [
            Passage(
                source=r["source"],
                heading=r["heading"] or "",
                content=r["content"],
                score=r.get("@search.reranker_score") or r["@search.score"],
            )
            for r in self._search.search(**kwargs)
        ]
