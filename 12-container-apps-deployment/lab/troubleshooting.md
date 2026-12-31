# Container Apps Deployment: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `TasksOperationsNotAllowed` from `az acr build` | Registry build tasks are blocked on some free or trial subscriptions | Build locally with Docker and push after `az acr login` |
| Image pull fails | AcrPull has not applied yet | Wait a few minutes and deploy again |
| `403` from your own address | Your IP address changed, or a VPN is on | Deploy again with the new address |
| `503` from `/ask` while `/healthz` is fine | The app's identity lacks a role | Read the logs, then check `infra/modules/access.bicep` |
| First request times out | Scaling up from zero | Try again |
