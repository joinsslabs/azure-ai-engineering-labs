# Responses API and Structured Output: Architecture Flow

```mermaid
flowchart LR
  request[Employee request] --> api[Responses API]
  schema[Pydantic schema] --> api
  api --> parsed{Parsed?}
  parsed -->|yes| record[team, urgent, summary]
  parsed -->|no| handle[Refused or cut off: handle it]
```

## Design decisions
- **An `unknown` team exists on purpose.** Without it, the model must guess when nothing fits.
- **`store=False`.** Responses are otherwise kept by the service for later retrieval. Employee requests should not be.
- **No `temperature`.** Reasoning models do not accept it. Use reasoning effort to trade depth for speed.
- **A valid shape is not a correct answer.** The schema guarantees `urgent` is true or false, not that it is right.
