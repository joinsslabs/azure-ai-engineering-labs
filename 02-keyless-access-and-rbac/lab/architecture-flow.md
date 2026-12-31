# Keyless Access and RBAC: Architecture Flow

```mermaid
flowchart LR
  dev[Developer: az login] --> entra[Microsoft Entra ID]
  app[API identity] --> entra
  job[Ingestion identity] --> entra
  entra -->|token| foundry[Foundry resource]
  entra -->|token| search[Azure AI Search]
```

## Design decisions
| Identity | Foundry | Search | Registry |
| --- | --- | --- | --- |
| You | Foundry User | Service Contributor, Index Data Contributor | none |
| API | Foundry User | Index Data **Reader** | AcrPull |
| Ingestion job | Foundry User | Service Contributor, Index Data Contributor | AcrPull |

The public API can read the index but cannot change it. If the API is compromised, the documents it answers from are not.

**Owner is not enough.** Owner and Contributor manage a resource. They carry no data actions, so they cannot call a model.

**A detail worth knowing:** Foundry User includes the `listkeys` action. Setting `disableLocalAuth` is what makes those keys useless.
