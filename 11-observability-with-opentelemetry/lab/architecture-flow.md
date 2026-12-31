# Observability with OpenTelemetry: Architecture Flow

```mermaid
flowchart LR
  subgraph trace[One request]
    ask[rag.ask] --> retrieve[rag.retrieve]
    ask --> shield[rag.shield]
    ask --> chat[chat]
  end
  trace --> appi[Application Insights] --> kql[KQL queries]
```

## Design decisions
- **Content is not recorded.** Questions about parental leave or illness are personal data. The trace holds counts, durations and token use.
- **Health probes are excluded**, or they would drown out real requests.
- **The code depends on OpenTelemetry**, so only `src/azure_ai_labs/telemetry.py` would change if you moved to another backend.
