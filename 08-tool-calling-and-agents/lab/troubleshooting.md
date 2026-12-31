# Tool Calling and Agents: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `The agent did not finish within 5 steps` | A tool keeps failing and the model keeps retrying | Print the tool results; make error messages say what to do |
| `400` about a missing reasoning item | Reasoning items were dropped from the history | Append all of `response.output`, not only the tool calls |
| `403` in `foundry_agent.py` | You lack Foundry User on the resource | See module 02 |
| `FOUNDRY_PROJECT_NAME is not set` | An old `.env` file | Run `scripts/write-env.sh rg-ai-labs` |
