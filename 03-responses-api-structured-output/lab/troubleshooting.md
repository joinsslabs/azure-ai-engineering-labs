# Responses API and Structured Output: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `400 Unsupported parameter: temperature` | You added a parameter reasoning models reject | Remove it |
| Empty result with status `incomplete` | `max_output_tokens` is too low | Raise it |
| `404 DeploymentNotFound` | `CHAT_DEPLOYMENT` is a model name | Use the deployment name, `chat` |
| `429` | You reached the tokens-per-minute limit | Wait. The client already retries three times |
