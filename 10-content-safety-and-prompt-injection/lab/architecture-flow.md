# Content Safety and Prompt Injection: Architecture Flow

```mermaid
flowchart LR
  user[User text] --> shield[Prompt Shields]
  docs[Retrieved passages] --> shield
  shield -->|attack| block[HTTP 400]
  shield -->|service error| closed[HTTP 503]
  shield -->|clean| model[Model] --> filter[Built-in content filter] --> out[Answer]
```

## Design decisions
| Layer | Where | Stops |
| --- | --- | --- |
| Least privilege | API identity can only read | Damage after a successful attack |
| Tool design | Module 08 | Access to other people's data |
| Prompt Shields | `src/azure_ai_labs/safety.py` | Known attack patterns |
| Instructions | `src/azure_ai_labs/rag.py` | Some attempts, not reliably |
| Content filter | On the model deployment | Harmful content in and out |

**Fail closed.** If the safety service is down, the request fails. The alternative is that an attacker only needs to wait for an outage.

**Batching.** One call accepts up to 5 documents and 10,000 characters, so longer input is split instead of cut off.
