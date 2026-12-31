# Foundry Foundation Setup: Architecture Flow

```mermaid
flowchart LR
  you[You] -->|az deployment| rg[Resource group]
  rg --> foundry[Foundry resource]
  foundry --> project[Project: policy-assistant]
  foundry --> chat[Deployment: chat]
  foundry --> emb[Deployment: embedding]
  rg --> search[Azure AI Search]
  rg --> platform[Registry, Container Apps, Application Insights]
  budget[Budget alert] -.watches.-> rg
```

## Design decisions
- **Deployment names are roles, not models.** Code asks for `chat`, so swapping the model behind it is an infrastructure change, not a code change.
- **Automatic upgrades are off.** A model change should pass the evaluation in module 09 first.
- **API keys are disabled.** Module 02 explains what replaces them.
