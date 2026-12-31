# Container Apps Deployment: Architecture Flow

```mermaid
flowchart LR
  src[Source] -->|az acr build| acr[Container registry]
  acr -->|AcrPull| app[API container]
  acr -->|AcrPull| job[Ingestion job]
  you[Your IP address] -->|HTTPS| app
  app --> foundry[Foundry]
  app --> search[Search: read]
  job --> search2[Search: write]
```

## Design decisions
- **Restricted to one address range.** The API has no user sign-in, and each call costs money. With no `allowedClientCidr`, it is not reachable from the internet at all. Real use needs authentication.
- **The health check does not call Azure.** If it did, a throttled model would make the platform restart healthy containers.
- **Scale to zero.** Idle cost is low, and the first request after a pause is slow. Set `minReplicas: 1` if that matters.
- **The container does not run as root.**
