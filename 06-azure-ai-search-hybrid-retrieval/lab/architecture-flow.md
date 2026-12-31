# Azure AI Search: Hybrid Retrieval: Architecture Flow

```mermaid
flowchart LR
  q[Question] --> k[Keyword search]
  q --> e[Embedding] --> v[Vector search]
  k --> f[Merge rankings]
  v --> f
  f --> r[Semantic reranker]
  r --> p[Top passages]
```

## Design decisions
The index in `src/azure_ai_labs/search_index.py` stores each chunk once with text fields and a vector field. The vector is hidden, so it is searchable but never returned.

Scores from different modes are on different scales. Compare the order of results, not the numbers.
