# CI/CD with GitHub Actions and OIDC: Validation Checks

- `ci` passes on the pull request
- `deploy` signs in with no secret stored in GitHub
- The deliberately failing gate stops the run before the image is built
- An earlier image can be deployed again

**Explain it:** What would an attacker need in order to deploy through this pipeline?
