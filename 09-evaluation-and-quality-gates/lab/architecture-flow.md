# Evaluation and Quality Gates: Architecture Flow

```mermaid
flowchart LR
  data[golden.jsonl] --> pipeline[RAG pipeline]
  pipeline --> code[Checks in code]
  pipeline --> judge[Model as judge]
  code --> summary[Scores]
  judge --> summary
  summary --> gate{Above thresholds?}
  gate -->|yes| pass[Exit 0]
  gate -->|no| fail[Exit 1]
```

## Design decisions
| Metric | Question it answers | Judged by |
| --- | --- | --- |
| `retrieval_hit` | Was the right document retrieved? | Code |
| `fact_match` | Does the answer contain the expected facts? | Code |
| `abstention` | Did it answer when it could, and decline when it could not? | Code |
| `groundedness` | Is every claim supported by the passages? | Model |

- **Code before judges.** Three of the four metrics are free of judge error.
- **The judge is the same model as the assistant here**, to keep the lab cheap. It may share the assistant's blind spots. Compare it with human labels before you rely on it.
- **Twelve questions are a smoke test.** One wrong answer moves a score by about ten points, so small differences mean nothing. Aim for a hundred or more in a real project.
