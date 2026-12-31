# 11 Observability with OpenTelemetry

This module traces each question through retrieval, safety check and model call, and sends the result to Application Insights.

## Why it matters
"It was slow yesterday" and "why did cost double?" can only be answered with data recorded at the time. Traces show which step was slow and which one used the tokens.

## What you will learn
- How spans describe a RAG request
- Which attributes to record, using the OpenTelemetry `gen_ai` names
- Why prompts and answers are left out by default
- How to query latency and token use

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [12 Container Apps Deployment](../12-container-apps-deployment/README.md)
