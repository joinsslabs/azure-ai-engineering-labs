# Keyless Access and RBAC: Validation Checks

| Check | Expected |
| --- | --- |
| `who_am_i.py` | Your tenant and object ID, and no token |
| Role list | Foundry User for you and for two service principals |
| Call without the role | `401` or `403` |
| Call after restoring the role | An answer |

**Explain it:** Why can a subscription Owner not call the model? What would change if the API shared the ingestion job's identity?
