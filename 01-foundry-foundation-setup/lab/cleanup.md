# Foundry Foundation Setup: Cleanup

Keep these resources if you are continuing. Azure AI Search and the container registry are billed for as long as they exist, even when idle, so delete the group when you take a longer break.

```bash
az group delete --name rg-ai-labs --yes
```
Foundry resources are soft-deleted. Purge yours if you plan to deploy to the same resource group name again:
```bash
az cognitiveservices account list-deleted --output table
az cognitiveservices account purge --location <region> --resource-group rg-ai-labs --name <foundry-name>
```
