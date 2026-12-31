# CI/CD with GitHub Actions and OIDC: Implementation Steps

## Step 1: Create the trust
GitHub identifies a repository by name and ID, as in `octo-org@123456/octo-repo@456789`. Get yours with the [GitHub CLI](https://cli.github.com):
```bash
REPO="$(gh api "repos/<owner>/<repo>" --jq '"\(.owner.login)@\(.owner.id)/\(.name)@\(.id)"')"
echo "$REPO"
scripts/setup-github-oidc.sh rg-ai-labs "$REPO"
```
The IDs stop someone who later takes over the name from signing in. Repositories created before July 15, 2026 and not renamed or moved since use the older form: pass plain `<owner>/<repo>` for those.

## Step 2: Create the GitHub environment
In the repository, go to **Settings > Environments**, create `production` and add yourself as a required reviewer. Add the four variables the script printed. Also add `ALLOWED_CLIENT_CIDR`, for example `203.0.113.7/32`. These are variables, not secrets.

## Step 3: Open a pull request
Change a sentence in a README, open a pull request and watch the `ci` workflow in `.github/workflows/ci.yml`.

## Step 4: Deploy
Start the `deploy` workflow from the **Actions** tab, approve it, and follow the steps.

## Step 5: Watch the gate work
On a branch, set `fact_match` to `1.1` in `data/eval/thresholds.json`, which no run can reach. In **Settings > Environments**, allow that branch if you restricted branches, then run `deploy` from it. It should stop before building. Delete the branch.

## Step 6: Roll back
```bash
az acr repository show-tags --name "$REGISTRY" --repository assistant --orderby time_desc -o table
az deployment group create -g rg-ai-labs -n main --template-file infra/main.bicep \
  --parameters containerImage="$REGISTRY.azurecr.io/assistant:<earlier-tag>" allowedClientCidr="<your-cidr>"
```
