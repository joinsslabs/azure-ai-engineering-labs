# CI/CD with GitHub Actions and OIDC: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `AADSTS700213` or "no matching federated identity" | The repository or environment name differs from the trusted subject | Compare it with the output of `az ad app federated-credential list` |
| "Unable to get ACTIONS_ID_TOKEN_REQUEST_URL" | The `id-token: write` permission is missing | Restore it in the workflow |
| `403` in the quality gate | Roles have not applied yet | Wait ten minutes and run it again |
| The API became unreachable after a deployment | `ALLOWED_CLIENT_CIDR` is not set, so the app is internal | Set the variable and run again |
