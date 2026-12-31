# CI/CD with GitHub Actions and OIDC: Cleanup

```bash
az ad app delete --id <AZURE_CLIENT_ID>
```
Also delete the `production` environment in GitHub if you no longer need it.
