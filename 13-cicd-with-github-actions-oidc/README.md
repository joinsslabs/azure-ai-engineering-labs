# 13 CI/CD with GitHub Actions and OIDC

Changes are tested on every pull request. Deployments run from GitHub, sign in to Azure without a stored secret, and stop if the evaluation fails.

## Why it matters
An ordinary pipeline proves that code runs. An AI pipeline also has to show that answers are still good, because a one-line prompt change can break them without failing a single unit test.

## What you will learn
- How workload identity federation replaces a client secret
- Which checks belong on a pull request and which before a deployment
- How the module 09 gate stops a bad release
- How to roll back

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [14 Bicep Infrastructure as Code](../14-bicep-infrastructure-as-code/README.md)
