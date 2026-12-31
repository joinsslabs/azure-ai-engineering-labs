# 12 Container Apps Deployment

The assistant moves from your laptop to Azure Container Apps, with a managed identity in place of your own sign-in.

## Why it matters
Deployment is where hidden assumptions surface: a file that only exists locally, a role that only you have, or an endpoint that is suddenly open to everyone.

## What you will learn
- How to build an image in the registry without local Docker
- How a managed identity replaces `az login` with no code change
- What startup, liveness and readiness probes should check
- Why an AI endpoint without sign-in must not be public

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [13 CI/CD with GitHub Actions and OIDC](../13-cicd-with-github-actions-oidc/README.md)
