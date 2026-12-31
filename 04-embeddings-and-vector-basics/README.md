# 04 Embeddings and Vector Basics

An embedding turns text into a list of numbers so that texts with similar meaning end up close together. This module ranks sentences by meaning, with nothing hidden behind a search service.

## Why it matters
Vector search is easier to debug once you have seen it as arithmetic. It also shows early where embeddings are weak: exact codes, names and negation.

## What you will learn
- What an embedding is, and what cosine similarity measures
- Why scores rank results but are not probabilities
- Why queries and documents must use the same embedding model
- Which kinds of query embeddings handle badly

## Code
- [`code/similarity.py`](code/similarity.py): Rank sentences by meaning, using embeddings and cosine similarity.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [05 Document Intelligence Ingestion](../05-document-intelligence-ingestion/README.md)
