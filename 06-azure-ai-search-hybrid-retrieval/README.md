# 06 Azure AI Search: Hybrid Retrieval

This module compares four ways to find the right passage: keyword, vector, hybrid (both combined) and hybrid with semantic reranking. You measure them on the same questions rather than trusting a general claim about which is best.

## Why it matters
A model cannot answer from a passage it never received. Retrieval is therefore the first thing to measure when answers are wrong.

## What you will learn
- What keyword and vector search each miss
- How hybrid search merges two rankings
- What semantic reranking adds, and what it costs
- How to measure retrieval separately from answers

## Code
- [`code/compare_modes.py`](code/compare_modes.py): Compare keyword, vector, hybrid and semantic retrieval on the golden questions.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [07 RAG Application with Citations](../07-rag-application-with-citations/README.md)
