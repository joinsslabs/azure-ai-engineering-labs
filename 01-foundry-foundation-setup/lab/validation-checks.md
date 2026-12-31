# Foundry Foundation Setup: Validation Checks

| Check | Command | Expected |
| --- | --- | --- |
| Deployments exist | `az cognitiveservices account deployment list -g rg-ai-labs -n <foundry-name> -o table` | `chat` and `embedding`, both `Succeeded` |
| Keys are off | `az cognitiveservices account show -g rg-ai-labs -n <foundry-name> --query properties.disableLocalAuth` | `true` |
| The model answers | `python 01-foundry-foundation-setup/code/hello_model.py` | One sentence and a token count |

**Explain it:** What is the difference between a model and a deployment? Why does the code never mention `gpt-6-luna`?
