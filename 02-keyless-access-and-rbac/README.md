# 02 Keyless Access and RBAC

Every call in this repository is made with a Microsoft Entra ID identity. There are no API keys to store, rotate or leak. This module shows which identity is used where, and which role lets it do what.

## Why it matters
A leaked model key is a direct route to someone else's bill, and it does not tell you who used it. Identities are attributable, can be limited to one resource, and can be revoked individually.

## What you will learn
- How `DefaultAzureCredential` picks an identity on a laptop and in Azure
- The difference between control-plane and data-plane permissions
- Why the API and the ingestion job have separate identities
- Why roles are referenced by ID rather than name

## Code
- [`code/who_am_i.py`](code/who_am_i.py): Show which identity DefaultAzureCredential picked. Prints claims, never the token.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [03 Responses API and Structured Output](../03-responses-api-structured-output/README.md)
