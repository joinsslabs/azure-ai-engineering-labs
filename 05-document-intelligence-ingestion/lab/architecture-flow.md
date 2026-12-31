# Document Intelligence Ingestion: Architecture Flow

```mermaid
flowchart LR
  pdf[PDF or scan] --> di[Document Intelligence layout model]
  di --> md[Markdown]
  md --> chunk[Chunks with heading path]
  chunk --> emb[Embedding deployment]
  emb --> index[Search index]
  index --> stale[Remove stale chunks]
```

## Design decisions
- **Heading path on every chunk.** "Up to 5 unused days carry over" is ambiguous on its own. Under "Leave policy > Annual leave" it is not.
- **1,200 characters at most.** Small enough to be specific, and five of them fit in one Prompt Shields call (module 10).
- **Stable IDs.** An ID is a hash of the file name and position, so running ingestion twice does not create duplicates.
- **Stale chunks are deleted.** Otherwise the assistant keeps quoting a withdrawn policy.
