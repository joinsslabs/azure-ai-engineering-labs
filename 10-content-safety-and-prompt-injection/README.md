# 10 Content Safety and Prompt Injection

Prompt injection is text that tries to take over the model, either typed by a user or hidden in a document. This module tests Prompt Shields against both and places it among the other defences.

## Why it matters
In a RAG system, anyone who can edit a document can put text in front of your model. That includes the authors of files nobody has reviewed.

## What you will learn
- The difference between direct and indirect injection
- What Prompt Shields detects, and its limits per request
- Why a safety check should fail closed
- Why detection is one layer and not the solution

## Code
- [`code/attack_suite.py`](code/attack_suite.py): Send known attack patterns and ordinary questions through Prompt Shields.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [11 Observability with OpenTelemetry](../11-observability-with-opentelemetry/README.md)
