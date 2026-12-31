# Keyless Access and RBAC: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `DefaultAzureCredential failed to retrieve a token` | You are not signed in | Run `az login` |
| Token is for the wrong tenant | You belong to several tenants | `az login --tenant <tenant-id>` |
| Access still works after step 4 | The change has not applied yet, or a group or higher scope also grants the role | Wait, then check with `az role assignment list --assignee "$ME" --all` |
| Role name not found | Foundry roles were renamed from "Azure AI ..." in 2026 | Use the role ID |
