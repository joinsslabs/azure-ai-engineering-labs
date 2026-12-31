# Observability with OpenTelemetry: Implementation Steps

## Step 1: Start the API
```bash
uvicorn azure_ai_labs.api:create_app --factory --port 8000
```

## Step 2: Send some traffic
```bash
for q in "How much annual leave do I get?" "Who approves a 700 EUR expense?" "What is the CEO salary?"; do
  curl -s http://localhost:8000/ask -H 'Content-Type: application/json' -d "{\"question\": \"$q\"}"; echo
done
```

## Step 3: Find a trace
Wait about five minutes. In the Azure portal, open the Application Insights resource, select **Search**, and open one `POST /ask` request.

## Step 4: Ask where the time goes
Run this under **Logs**:
```kusto
dependencies
| where timestamp > ago(1h)
| where name in ("rag.retrieve", "rag.shield") or name startswith "chat "
| summarize calls = count(), p50 = percentile(duration, 50), p95 = percentile(duration, 95) by name
```

## Step 5: Ask where the tokens go
```kusto
dependencies
| where timestamp > ago(1d) and name startswith "chat "
| extend input = tolong(customDimensions["gen_ai.usage.input_tokens"]),
         output = tolong(customDimensions["gen_ai.usage.output_tokens"])
| summarize calls = count(), input = sum(input), output = sum(output) by bin(timestamp, 1h)
```

## Step 6: Track unanswered questions
```kusto
dependencies
| where name == "rag.ask"
| summarize total = count(), unanswered = countif(tostring(customDimensions["rag.answerable"]) =~ "false")
```
A rising share of unanswered questions often means a document is missing.
