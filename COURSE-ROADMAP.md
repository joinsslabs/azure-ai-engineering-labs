# Course Roadmap

Each module adds one part to the same system.

## Phase 1: Build the application

| # | Module | What you have at the end |
| --- | --- | --- |
| 01 | [Foundry Foundation Setup](01-foundry-foundation-setup/README.md) | A deployed platform, a budget alert and a first model reply |
| 02 | [Keyless Access and RBAC](02-keyless-access-and-rbac/README.md) | Calls that work by identity, and proof that keys do not |
| 03 | [Responses API and Structured Output](03-responses-api-structured-output/README.md) | Requests turned into typed, validated records |
| 04 | [Embeddings and Vector Basics](04-embeddings-and-vector-basics/README.md) | Sentences ranked by meaning, and known weak spots |
| 05 | [Document Intelligence Ingestion](05-document-intelligence-ingestion/README.md) | Documents converted, chunked and indexed |
| 06 | [Azure AI Search: Hybrid Retrieval](06-azure-ai-search-hybrid-retrieval/README.md) | Four search modes compared on the same questions |
| 07 | [RAG Application with Citations](07-rag-application-with-citations/README.md) | An assistant that cites its sources or says it does not know |
| 08 | [Tool Calling and Agents](08-tool-calling-and-agents/README.md) | A tool-calling loop with limits and human approval |

## Phase 2: Run it in production

| # | Module | What you have at the end |
| --- | --- | --- |
| 09 | [Evaluation and Quality Gates](09-evaluation-and-quality-gates/README.md) | Scores, thresholds and a pass or fail result |
| 10 | [Content Safety and Prompt Injection](10-content-safety-and-prompt-injection/README.md) | Attack tests, and a check that fails closed |
| 11 | [Observability with OpenTelemetry](11-observability-with-opentelemetry/README.md) | Traces with latency and token use per step |
| 12 | [Container Apps Deployment](12-container-apps-deployment/README.md) | The API and ingestion job running in Azure |
| 13 | [CI/CD with GitHub Actions and OIDC](13-cicd-with-github-actions-oidc/README.md) | Deployment without secrets, stopped by a failed evaluation |
| 14 | [Bicep Infrastructure as Code](14-bicep-infrastructure-as-code/README.md) | Previewed changes and detected drift |
| 15 | [AI Gateway with API Management](15-ai-gateway-with-api-management/README.md) | Token limits and usage reports per team |
| 16 | [Private Networking Capstone](16-private-networking-capstone/README.md) | Private data services and an architecture review |

## What depends on what

```mermaid
flowchart LR
  m01[01 Foundation] --> m02[02 Access]
  m01 --> m03[03 Responses]
  m01 --> m04[04 Embeddings]
  m01 --> m08[08 Agents]
  m01 --> m14[14 Bicep]
  m01 --> m15[15 Gateway]
  m04 --> m05[05 Ingestion]
  m05 --> m06[06 Retrieval]
  m06 --> m07[07 RAG]
  m07 --> m09[09 Evaluation]
  m07 --> m10[10 Safety]
  m07 --> m11[11 Observability]
  m07 --> m12[12 Deployment]
  m09 --> m13[13 CI/CD]
  m12 --> m13
  m12 --> m16[16 Capstone]
```
