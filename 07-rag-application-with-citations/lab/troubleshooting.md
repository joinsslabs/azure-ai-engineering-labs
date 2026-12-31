# RAG Application with Citations: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| "Not found" for something that is covered | The passage was not retrieved | Check retrieval first with module 06 |
| The answer is right but the citation is wrong | The model picked a neighbouring passage | Add the question to the golden dataset and measure it |
| `503` from the API | A service call failed | Read the API's terminal output: the cause is logged there |
| `403` from `shieldPrompt` | The role on the Foundry resource is missing | See module 02 |
