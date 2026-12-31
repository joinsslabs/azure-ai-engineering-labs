"""Compare keyword, vector, hybrid and semantic retrieval on the golden questions."""

import json

from azure_ai_labs.clients import openai_client, search_client
from azure_ai_labs.config import Settings
from azure_ai_labs.evaluation import DATASET
from azure_ai_labs.retrieval import Retriever

TOP = 1


def main() -> None:
    settings = Settings.from_env()
    retriever = Retriever(settings, openai_client(settings), search_client(settings))
    cases = [json.loads(line) for line in DATASET.read_text(encoding="utf-8").splitlines()]
    cases = [case for case in cases if case["answerable"]]
    for mode in ("keyword", "vector", "hybrid", "semantic"):
        misses = []
        for case in cases:
            found = {p.source for p in retriever.retrieve(case["question"], mode, TOP)}
            if case["source"] not in found:
                misses.append(case["question"])
        print(f"{mode:9} hit@{TOP} = {1 - len(misses) / len(cases):.2f}")
        for question in misses:
            print(f"          missed: {question}")


if __name__ == "__main__":
    main()
