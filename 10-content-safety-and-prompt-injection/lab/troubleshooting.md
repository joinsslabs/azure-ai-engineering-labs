# Content Safety and Prompt Injection: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `404` from `shieldPrompt` | Prompt Shields is not available in your region | Check the Content Safety region list |
| Every question is blocked | A poisoned passage is retrieved each time | Remove the document and ingest again |
| Attack is allowed | Detection is probabilistic | Add it to the suite, and rely on the other layers |
