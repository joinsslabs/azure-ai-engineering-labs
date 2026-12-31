# AI Gateway with API Management: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `401` with a correct key | The gateway's own role on Foundry has not applied yet | Wait ten minutes |
| `404` | The URL lacks `/llm/v1` | Use the `gatewayUrl` output as it is |
| `503` after several errors | The circuit breaker is open | Wait 30 seconds, then find the cause |
| Metrics have no team | Custom dimensions are not enabled | Redeploy `infra/main.bicep`, which sets this on Application Insights |
