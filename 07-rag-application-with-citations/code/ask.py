"""Ask the policy assistant one question from the command line."""

import sys

from azure_ai_labs.config import Settings
from azure_ai_labs.rag import build_pipeline

question = " ".join(sys.argv[1:]) or "How many days of annual leave do I get?"
answer = build_pipeline(Settings.from_env()).ask(question)
print(answer.text)
for passage in answer.citations:
    print(f"  source: {passage.source} | {passage.heading}")
