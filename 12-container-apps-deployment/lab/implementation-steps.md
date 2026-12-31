# Container Apps Deployment: Implementation Steps

## Step 1: Build the image in Azure
```bash
RG=rg-ai-labs
REGISTRY="$(az deployment group show -g "$RG" -n main --query properties.outputs.registryName.value -o tsv)"
az acr build --registry "$REGISTRY" --image assistant:1.0 .
```

## Step 2: Deploy it for your address only
```bash
az deployment group create -g "$RG" -n main --template-file infra/main.bicep \
  --parameters developerPrincipalId="$(az ad signed-in-user show --query id -o tsv)" \
    containerImage="$REGISTRY.azurecr.io/assistant:1.0" \
    allowedClientCidr="$(curl -s https://api.ipify.org)/32"
```

## Step 3: Call it
```bash
FQDN="$(az deployment group show -g "$RG" -n main --query properties.outputs.appFqdn.value -o tsv)"
curl -s "https://$FQDN/healthz"
curl -s "https://$FQDN/ask" -H 'Content-Type: application/json' \
  -d '{"question": "How much annual leave do I get?"}'
```

## Step 4: Check the restriction
Open `https://<fqdn>/healthz` on a phone with Wi-Fi switched off. Expect `403`.

## Step 5: Run ingestion as a job
```bash
az containerapp job start -g "$RG" -n ingest-policies
az containerapp job execution list -g "$RG" -n ingest-policies -o table
```

## Step 6: Read the logs
```bash
az containerapp logs show -g "$RG" -n policy-assistant --tail 50
```
