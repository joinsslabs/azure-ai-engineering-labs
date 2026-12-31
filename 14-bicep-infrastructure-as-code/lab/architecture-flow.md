# Bicep Infrastructure as Code: Architecture Flow

```mermaid
flowchart TD
  main[main.bicep] --> ai[ai: Foundry, models, Search]
  main --> platform[platform: logs, registry, environment, identities]
  main --> access[access: all role assignments]
  main --> app[app: API and job, only with an image]
  main --> net[network and private endpoints, optional]
  ai --> access
  platform --> access
  access --> app
```

## Design decisions
- **All role assignments are in one file**, `infra/modules/access.bicep`, so a security review has one place to look.
- **Role assignment names are derived with `guid()`** from scope, principal and role, so a second run updates rather than duplicates.
- **Model deployments run one after the other.** Two at once on the same account can fail with a conflict.
- **The app is optional**, because the image cannot exist before the registry does.
