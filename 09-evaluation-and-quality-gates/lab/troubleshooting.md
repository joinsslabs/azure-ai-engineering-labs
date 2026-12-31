# Evaluation and Quality Gates: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `429` during a run | The run exceeds your tokens-per-minute capacity | Wait, or raise `chatCapacity` |
| `fact_match` is low but answers look right | The expected text is too specific, such as "31 March" against "March 31" | Choose facts that survive rewording |
| The gate passes sometimes | A score sits on the threshold | Add questions before you adjust the threshold |
