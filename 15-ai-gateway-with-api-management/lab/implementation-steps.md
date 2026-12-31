# AI Gateway with API Management: Implementation Steps

## Step 1: Deploy the gateway
```bash
RG=rg-ai-labs
source .env
APPI="$(az deployment group show -g "$RG" -n main --query properties.outputs.appInsightsName.value -o tsv)"
az deployment group create -g "$RG" -n gateway --template-file infra/gateway.bicep \
  --parameters foundryName="$FOUNDRY_RESOURCE_NAME" appInsightsName="$APPI" publisherEmail="you@example.com"
```

## Step 2: Read the policy
Open `infra/policies/llm-gateway.xml` and find the five things it does.

## Step 3: Get team A's key
```bash
export GATEWAY_URL="$(az deployment group show -g "$RG" -n gateway --query properties.outputs.gatewayUrl.value -o tsv)"
APIM="$(az deployment group show -g "$RG" -n gateway --query properties.outputs.gatewayName.value -o tsv)"
APIM_ID="$(az resource show -g "$RG" -n "$APIM" --resource-type Microsoft.ApiManagement/service --query id -o tsv)"
export GATEWAY_KEY="$(az rest --method post \
  --uri "https://management.azure.com$APIM_ID/subscriptions/team-a/listSecrets?api-version=2024-05-01" \
  --query primaryKey -o tsv)"
```

## Step 4: Reach the limit
```bash
python 15-ai-gateway-with-api-management/code/call_gateway.py
```

## Step 5: Check that team B is unaffected
Straight after the `429`, repeat step 3 with `team-b` and run the script again. Its first call should succeed.

## Step 6: Report use per team
After a few minutes, run this in Application Insights:
```kusto
customMetrics
| where timestamp > ago(1h) and name has "Tokens"
| summarize tokens = sum(valueSum) by name, team = tostring(customDimensions["Team"])
```
