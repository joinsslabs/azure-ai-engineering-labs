# 01 Foundry Foundation Setup

A Microsoft Foundry resource is the Azure resource behind models, agents and AI services such as Document Intelligence. This module creates one with a project and two model deployments, plus the search service and hosting used by later modules, and puts a budget alert in place first.

## Why it matters
Most first-week problems on an AI project are not about prompts. They are a missing quota, a model that is not offered in the chosen region, or a bill nobody was watching. Settling these up front saves time in every later module.

## What you will learn
- How a resource, a project, a model and a deployment relate to each other
- How to check model availability, retirement dates and quota before you deploy
- What tokens-per-minute capacity means
- How to set a budget alert, and what it does not do

## Code
- [`code/hello_model.py`](code/hello_model.py): Send one request to the chat deployment.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [02 Keyless Access and RBAC](../02-keyless-access-and-rbac/README.md)
