#!/usr/bin/env bash
# Create an Entra application that GitHub Actions can use without a stored secret.
# Usage: scripts/setup-github-oidc.sh <resource-group> <repository>
# <repository> is owner@owner-id/repo@repo-id, or owner/repo if it was created before July 15, 2026.
set -euo pipefail
rg="${1:?Usage: scripts/setup-github-oidc.sh <resource-group> <repository>}"
repo="${2:?Usage: scripts/setup-github-oidc.sh <resource-group> <repository>}"
name="github-${repo//[\/@]/-}"

client_id="$(az ad app list --display-name "$name" --query '[0].appId' --output tsv)"
if [[ -z "$client_id" ]]; then
  client_id="$(az ad app create --display-name "$name" --query appId --output tsv)"
  az ad sp create --id "$client_id" --output none
fi
object_id="$(az ad sp show --id "$client_id" --query id --output tsv)"

# Only workflow jobs that run in this repository's "production" environment can sign in.
if [[ -z "$(az ad app federated-credential list --id "$client_id" \
  --query "[?name=='production'].name" --output tsv)" ]]; then
  az ad app federated-credential create --id "$client_id" --output none --parameters "{
    \"name\": \"production\",
    \"issuer\": \"https://token.actions.githubusercontent.com\",
    \"subject\": \"repo:$repo:environment:production\",
    \"audiences\": [\"api://AzureADTokenExchange\"]
  }"
fi

scope="$(az group show --name "$rg" --query id --output tsv)"
grant() {
  az role assignment create --assignee-object-id "$object_id" \
    --assignee-principal-type ServicePrincipal --role "$1" --scope "$scope" --output none
}
grant "Contributor"
# The template creates role assignments, which Contributor cannot do.
grant "Role Based Access Control Administrator"
grant "53ca6127-db72-4b80-b1b0-d745d6d5456d" # Foundry User: run the evaluation
grant "Search Index Data Reader"

echo "Add these as variables (not secrets) on the 'production' environment in GitHub:"
echo "  AZURE_CLIENT_ID=$client_id"
echo "  AZURE_TENANT_ID=$(az account show --query tenantId --output tsv)"
echo "  AZURE_SUBSCRIPTION_ID=$(az account show --query id --output tsv)"
echo "  AZURE_RESOURCE_GROUP=$rg"
