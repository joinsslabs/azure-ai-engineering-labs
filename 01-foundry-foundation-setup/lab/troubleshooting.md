# Foundry Foundation Setup: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `InsufficientQuota` | Your subscription has less capacity than requested | Pass `chatCapacity=10`, choose another region, or request quota |
| `ServiceModelDeprecating` or model not found | The model version is retired or not offered in the region | Pick a current one from step 1 and pass `chatModel='{"name":"...","version":"..."}'` |
| `401` or `403` straight after deploying | Role assignments take a few minutes to apply | Wait five minutes and try again |
| `RoleAssignmentUpdateNotPermitted` or an authorization error | You cannot create role assignments | Ask for the Role Based Access Control Administrator role on the resource group |
| `FlagMustBeSetForRestore` | A deleted resource with this name is still in soft-delete | Purge it, as shown in [cleanup.md](cleanup.md) |
