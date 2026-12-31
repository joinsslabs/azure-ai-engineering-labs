#!/usr/bin/env bash
# Write .env from the outputs of the last deployment of infra/main.bicep.
# Usage: scripts/write-env.sh <resource-group>
set -euo pipefail
rg="${1:?Usage: scripts/write-env.sh <resource-group>}"
out() {
  az deployment group show --resource-group "$rg" --name main \
    --query "properties.outputs.$1.value" --output tsv
}
foundry="$(out foundryName)"
project="$(out projectName)"
search="$(out searchEndpoint)"
insights="$(out appInsightsConnectionString)"
cat > .env <<EOF
FOUNDRY_RESOURCE_NAME=$foundry
FOUNDRY_PROJECT_NAME=$project
CHAT_DEPLOYMENT=chat
EMBEDDING_DEPLOYMENT=embedding
SEARCH_ENDPOINT=$search
SEARCH_INDEX=policies
APPLICATIONINSIGHTS_CONNECTION_STRING=$insights
EOF
echo "Wrote .env for $foundry"
