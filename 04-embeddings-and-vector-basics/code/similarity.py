"""Rank sentences by meaning, using embeddings and cosine similarity."""

import math

from azure_ai_labs.clients import openai_client
from azure_ai_labs.config import Settings
from azure_ai_labs.ingest import embed

QUERY = "How much holiday do I get?"
SENTENCES = [
    "Full-time employees receive 25 days of annual leave.",
    "Public holiday opening hours for our shops.",
    "Meals on business trips are reimbursed up to 60 EUR per day.",
    "Report a stolen device within 1 hour.",
]


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=True))
    return dot / (math.hypot(*a) * math.hypot(*b))


def main() -> None:
    settings = Settings.from_env()
    query, *others = embed(
        openai_client(settings), settings.embedding_deployment, [QUERY, *SENTENCES]
    )
    print(f"Query: {QUERY} ({len(query)} dimensions)")
    scored = zip((cosine(query, v) for v in others), SENTENCES, strict=True)
    for score, sentence in sorted(scored, reverse=True):
        print(f"{score:.3f}  {sentence}")


if __name__ == "__main__":
    main()
