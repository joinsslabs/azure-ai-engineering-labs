# Course Setup

## Tools

| Tool | Version | Check |
| --- | --- | --- |
| Azure CLI | A recent release | `az version` |
| Bicep | Installed through the Azure CLI | `az bicep install && az bicep version` |
| Python | 3.11 or later | `python3 --version` |
| Git | Any recent release | `git --version` |

You do not need Docker, because images are built in Azure. Commands are written for Bash. On Windows, use WSL or Azure Cloud Shell.

## Azure access

- A subscription where you can create resources and assign roles
- Model quota in one region, which module 01 shows you how to check
- For module 13, permission to register an application in Microsoft Entra ID

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Check it without Azure:

```bash
pytest
python scripts/validate_repo.py
```

Then sign in and register the resource providers. This is needed once per subscription:

```bash
az login
az extension add --name containerapp --upgrade
for p in CognitiveServices Search App ContainerRegistry OperationalInsights Insights ManagedIdentity Network ApiManagement Consumption; do
  az provider register --namespace "Microsoft.$p"
done
```

## Cost

Prices vary by region and change, so check the [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/). What matters is how each resource is billed:

| Resource | Billed | Advice |
| --- | --- | --- |
| Azure AI Search, Basic | Every hour it exists | Delete it during longer breaks |
| API Management, BasicV2 (module 15) | Every hour it exists | Delete it the same day |
| Private endpoints (module 16) | Every hour they exist, plus data | Delete them the same day |
| Container registry, Basic | Every day it exists | Small |
| Models, Document Intelligence | By use | Small for the sample data |
| Container Apps | By use, and scales to zero | Small |
| Logs | By volume, capped at 1 GB per day | Small |

Module 01 sets up a budget alert. It warns you; it does not stop anything.

## Data

Use only the sample policies or documents you are allowed to upload. The chat and embedding models use `GlobalStandard` deployments, which may process requests outside your region. If your data must stay in one geography, choose a regional or data-zone deployment type in `infra/modules/ai.bicep`.
