# Container Apps Deployment: Validation Checks

| Check | Expected |
| --- | --- |
| `/healthz` from your address | `{"status":"ok"}` |
| `/ask` from your address | An answer with a citation |
| Any call from another network | `403` |
| Ingestion job | `Succeeded` |

**Explain it:** The image contains no credentials. How does it call the model?
