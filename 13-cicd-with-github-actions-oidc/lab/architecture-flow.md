# CI/CD with GitHub Actions and OIDC: Architecture Flow

```mermaid
flowchart LR
  pr[Pull request] --> ci[Lint, tests, docs, Bicep build]
  ci --> merge[Merge]
  merge --> run[Deploy workflow, started by hand]
  run --> approve[Environment approval]
  approve --> oidc[OIDC sign-in]
  oidc --> gate{Evaluation gate}
  gate -->|pass| build[Build image] --> deploy[Deploy] --> health[Wait for healthy revision]
  gate -->|fail| stop[Stop]
```

## Design decisions
- **Pull requests never touch Azure.** The tests use fakes, so contributions from forks need no credentials.
- **The federated credential trusts one repository and one environment**, not every branch.
- **Images are tagged with the commit**, so you can always tell what is running.
- **The deploying identity is powerful.** It needs to assign roles because the template does. Require a reviewer on the `production` environment.
- **What the gate covers.** It runs this commit's prompts and code against the live index and the live model deployment. Changes to the documents or the model take effect after the gate, so evaluate those separately.
