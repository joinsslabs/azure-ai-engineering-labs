# Private Networking Capstone: Implementation Steps

## Step 1: Deploy to a new resource group
A Container Apps environment cannot be moved into a network later, so this is a separate copy.
```bash
RG=rg-ai-labs-private
az group create -n "$RG" -l swedencentral
az deployment group create -g "$RG" -n main --template-file infra/main.bicep \
  --parameters privateNetworking=true developerPrincipalId="$(az ad signed-in-user show --query id -o tsv)"
```

## Step 2: Build and deploy the app
```bash
REGISTRY="$(az deployment group show -g "$RG" -n main --query properties.outputs.registryName.value -o tsv)"
az acr build --registry "$REGISTRY" --image assistant:1.0 .
az deployment group create -g "$RG" -n main --template-file infra/main.bicep \
  --parameters privateNetworking=true containerImage="$REGISTRY.azurecr.io/assistant:1.0" \
    allowedClientCidr="$(curl -s https://api.ipify.org)/32"
```

## Step 3: Prove your laptop is shut out
```bash
cp .env .env.public
scripts/write-env.sh "$RG"
python 01-foundry-foundation-setup/code/hello_model.py
```
Expect `403` with a message about public access or network rules.

## Step 4: Ingest from inside the network
```bash
az containerapp job start -g "$RG" -n ingest-policies
az containerapp job execution list -g "$RG" -n ingest-policies -o table
```

## Step 5: Ask through the app
```bash
FQDN="$(az deployment group show -g "$RG" -n main --query properties.outputs.appFqdn.value -o tsv)"
curl -s "https://$FQDN/ask" -H 'Content-Type: application/json' \
  -d '{"question": "How long can I work from Spain this year?"}'
```

## Step 6: Prepare your review
Write two pages, or give a ten-minute talk, that covers:
1. The problem and who uses the assistant
2. The architecture, following one question from start to finish
3. Evaluation scores, and how much you trust them
4. The three most likely failures, and how you would notice each one
5. Cost per 1,000 questions, from your token data in module 11
6. The known gaps, in the order you would close them
