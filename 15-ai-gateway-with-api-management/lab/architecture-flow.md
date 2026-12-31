# AI Gateway with API Management: Architecture Flow

```mermaid
flowchart LR
  a[Team A key] --> gw[API Management]
  b[Team B key] --> gw
  gw -->|token limit per team| gw
  gw -->|managed identity| foundry[Foundry resource]
  gw -->|tokens per team| appi[Application Insights]
```

## Design decisions
- **Keys identify callers; they do not open the model.** The policy deletes the caller's key and calls Foundry with the gateway's managed identity.
- **Limits follow usage.** With `estimate-prompt-tokens="false"`, a request that crosses the limit still completes and the next one is refused. Parallel requests can overshoot.
- **The limit is low on purpose**, at 2,000 tokens per minute, so that you can reach it.
- **The gateway can still be bypassed.** Anyone with a role on the Foundry resource can call it directly. Closing that path takes private networking and fewer role assignments.
