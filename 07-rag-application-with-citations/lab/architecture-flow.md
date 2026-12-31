# RAG Application with Citations: Architecture Flow

```mermaid
flowchart LR
  q[Question] --> r[Retrieve 5 passages]
  r --> s[Prompt Shields]
  s --> m[Model: answer + citation numbers]
  m --> c{Valid citation?}
  c -->|yes| a[Answer with sources]
  c -->|no| n[Not found]
```

## Design decisions
- **Citations are validated.** The model returns passage numbers. Code drops any that do not exist, and an answer with none left is replaced by "not found".
- **What this does not prove.** A valid number shows the passage exists, not that it supports the claim. Module 09 measures that.
- **Internal errors stay internal.** The API logs the detail and returns a general message.
