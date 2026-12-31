# Embeddings and Vector Basics: Architecture Flow

```mermaid
flowchart LR
  q[Question] --> e[Embedding deployment]
  s[Sentences] --> e
  e --> v[1,536 numbers each]
  v --> c[Cosine similarity]
  c --> r[Ranked sentences]
```

## Design decisions
Changing the embedding model later means embedding every document again, because vectors from different models cannot be compared. That makes it a more expensive decision than the choice of chat model.
