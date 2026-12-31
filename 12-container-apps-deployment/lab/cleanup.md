# Container Apps Deployment: Cleanup

```bash
az containerapp delete -g rg-ai-labs -n policy-assistant --yes
az containerapp job delete -g rg-ai-labs -n ingest-policies --yes
```
Keep them if you are continuing to module 13.
