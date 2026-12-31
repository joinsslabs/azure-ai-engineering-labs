# Bicep Infrastructure as Code: Implementation Steps

## Step 1: Compile it
```bash
az bicep build --file infra/main.bicep --stdout > /dev/null && echo valid
```

## Step 2: Preview with no changes
```bash
ME="$(az ad signed-in-user show --query id -o tsv)"
az deployment group what-if -g rg-ai-labs --template-file infra/main.bicep \
  --parameters developerPrincipalId="$ME"
```
Some lines will show differences that are not real, such as defaults filled in by Azure. Learn what this noise looks like before you need to spot a real change in it.

## Step 3: Create drift
```bash
source .env
FOUNDRY_ID="$(az cognitiveservices account show -g rg-ai-labs -n "$FOUNDRY_RESOURCE_NAME" --query id -o tsv)"
az tag update --resource-id "$FOUNDRY_ID" --operation Merge --tags owner=portal-edit --output none
```
Run step 2 again and find the change.

## Step 4: Change capacity through code
Preview with `chatCapacity=20` added to the parameters. Only the `chat` deployment should change in a meaningful way.

## Step 5: Put it right
If you deployed module 12, also pass `containerImage` and `allowedClientCidr`, as in that module.
```bash
az deployment group create -g rg-ai-labs -n main --template-file infra/main.bicep \
  --parameters developerPrincipalId="$ME"
```

## Step 6: Add a policy of your own
Add an `@allowed` list of regions to the `location` parameter, then try to deploy to a region that is not on it.
