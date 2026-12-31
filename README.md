# Azure AI Engineering Labs

Sixteen hands-on modules that take you from a first model call on Azure to a private, monitored and evaluated AI application with its own delivery pipeline.

You build one system throughout: a policy assistant for a fictional company, Harbor Outfitters. It answers employees' questions from company documents, cites its sources, and says so when it does not know.

```mermaid
flowchart LR
  user[Employee] --> app[API on Container Apps]
  app --> search[Azure AI Search]
  app --> shield[Prompt Shields]
  app --> model[Model in Microsoft Foundry]
  docs[Policy documents] --> ingest[Ingestion job] --> search
  app -.traces.-> insights[Application Insights]
  eval[Evaluation gate] -.controls releases.-> app
```

## Modules

### Phase 1: Build the application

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

### Phase 2: Run it in production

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

## Start here

1. Read [COURSE-SETUP.md](COURSE-SETUP.md) to install the tools, and to see what costs money.
2. Choose a route in [LEARNING-PATH.md](LEARNING-PATH.md).
3. Begin with [module 01](01-foundry-foundation-setup/README.md).

You can run the tests now, without an Azure account:

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]" && pytest
```

## What is in the repository

| Path | Contents |
| --- | --- |
| `01-...` to `16-...` | One folder per module: overview, lab guide and, where needed, scripts |
| `src/azure_ai_labs` | The application: ingestion, retrieval, RAG, agent, safety, evaluation, API |
| `infra` | Bicep templates for the platform, the budget, and the AI gateway |
| `data` | Sample policies, the evaluation questions and the quality thresholds |
| `tests` | Offline tests that use fakes in place of Azure |
| `.github/workflows` | Checks for pull requests, and a gated deployment |

Every lab has the same eight files: overview, architecture flow, prerequisites, implementation steps, validation checks, troubleshooting, cleanup and proof of execution.

## Principles

- **No API keys for Azure services.** Local authentication is disabled, and access uses Microsoft Entra ID. The one key in the course identifies callers of the gateway in module 15.
- **Measure, then decide.** Retrieval and answers are scored before anything is released.
- **Limits live in code.** What the assistant may do is not left to the prompt.
- **Gaps are written down.** Each design says what it does not protect against.

## Status

The Python code is covered by offline tests and the Bicep templates compile. **The labs have not yet been run end to end against a live Azure subscription.** Each `proof-of-execution.md` is an empty template for you to fill in.

Models, SDK versions and role names were checked against Microsoft's documentation in December 2026. They change often, so module 01 starts by checking what your region offers.

## Contributors

- Raphael Gab-Momoh ([@raphgm](https://github.com/raphgm))

## Credits

The one-folder-per-module layout was inspired by [pramodbn27/cloud-projects](https://github.com/pramodbn27/cloud-projects), which covers Azure DevOps and AKS. The text and code here were written separately.

## License

Released under the [MIT License](LICENSE).
