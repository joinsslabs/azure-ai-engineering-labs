# Foundry Foundation Setup: Implementation Steps

## Step 1: Choose a region and check it offers the models
```bash
LOCATION=swedencentral
az cognitiveservices model list --location "$LOCATION" \
  --query "[?model.name=='gpt-6-luna' || model.name=='text-embedding-3-small'].{name:model.name, version:model.version, status:model.lifecycleStatus}" \
  --output table
```
If a model is missing, try another region. If the version differs, pass your own `chatModel` parameter in step 5.

## Step 2: Check your quota
```bash
az cognitiveservices usage list --location "$LOCATION" \
  --query "[?contains(name.value, 'luna') || contains(name.value, 'embedding-3-small')].{name:name.value, used:currentValue, limit:limit}" \
  --output table
```
The template asks for 30 units per deployment, which is 30,000 tokens per minute.

## Step 3: Create the resource group
```bash
RG=rg-ai-labs
az group create --name "$RG" --location "$LOCATION"
```

## Step 4: Create the budget alert first
```bash
az deployment group create --resource-group "$RG" --template-file infra/budget.bicep \
  --parameters contactEmail="you@example.com" amount=50
```
A budget sends email. It does not stop spending, and cost data can lag by hours.

## Step 5: Deploy the platform
```bash
az deployment group create --resource-group "$RG" --name main \
  --template-file infra/main.bicep \
  --parameters developerPrincipalId="$(az ad signed-in-user show --query id --output tsv)"
```
Keep the name `main`: the helper scripts read this deployment's outputs.

## Step 6: Write your local settings
```bash
scripts/write-env.sh "$RG"
```

## Step 7: Call the model
```bash
python 01-foundry-foundation-setup/code/hello_model.py
```
