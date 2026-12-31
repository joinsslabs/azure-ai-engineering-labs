# Document Intelligence Ingestion: Validation Checks

| Check | Expected |
| --- | --- |
| First ingestion | "Indexed 12 chunks", 0 stale |
| Second ingestion | The same count, 0 stale |
| After removing a section | 11 chunks, 1 stale removed |

**Explain it:** What would users see if stale chunks were never removed?
