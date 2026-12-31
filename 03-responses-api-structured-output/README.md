# 03 Responses API and Structured Output

Applications need data they can act on, not prose they have to parse. This module calls the Responses API with a typed schema and routes employee requests to the right team.

## Why it matters
"Reply in JSON" works until it does not. With structured output the service constrains the reply to your schema, so the remaining errors are errors of judgement, which you can measure.

## What you will learn
- How instructions and input differ, and why user text belongs in the input
- How to define a schema with Pydantic and get typed objects back
- What to do when a reply is refused or cut off
- What `store`, `max_output_tokens` and reasoning effort control

## Code
- [`code/triage.py`](code/triage.py): Turn free-text requests into validated, typed records.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [04 Embeddings and Vector Basics](../04-embeddings-and-vector-basics/README.md)
