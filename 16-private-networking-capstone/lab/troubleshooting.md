# Private Networking Capstone: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Job fails with a name resolution error | A DNS zone or its network link is missing | Compare with `infra/modules/private-endpoints.bicep` |
| Job fails with `403` about public access | The name resolves to the public address | Check the private DNS records for that host |
| `InsufficientQuota` | The first environment is using your quota | Delete it, or lower `chatCapacity` |
| Error when changing `privateNetworking` on an existing group | The network of an environment is fixed at creation | Use a new resource group |
