# Keyless Access and RBAC: Implementation Steps

## Step 1: See who you are
```bash
python 02-keyless-access-and-rbac/code/who_am_i.py
```
`oid` is your object ID. `aud` is the service the token is for. The script prints claims only: a token is a credential, so never paste one anywhere.

## Step 2: List your role assignments on the Foundry resource
```bash
source .env
FOUNDRY_ID="$(az cognitiveservices account show -g rg-ai-labs -n "$FOUNDRY_RESOURCE_NAME" --query id -o tsv)"
az role assignment list --scope "$FOUNDRY_ID" \
  --query "[].{role:roleDefinitionName, principal:principalId, type:principalType}" --output table
```

## Step 3: Prove that keys do not work
```bash
az cognitiveservices account keys list -g rg-ai-labs -n "$FOUNDRY_RESOURCE_NAME" --output none
```
Expect an error saying local authentication is disabled.

## Step 4: Remove your access and watch it fail
```bash
ME="$(az ad signed-in-user show --query id --output tsv)"
ROLE=53ca6127-db72-4b80-b1b0-d745d6d5456d
az role assignment delete --assignee "$ME" --role "$ROLE" --scope "$FOUNDRY_ID"
```
Wait a few minutes, then run `python 01-foundry-foundation-setup/code/hello_model.py`. It should fail with `401` or `403`, even though you own the resource. If you were given the role at a higher scope as well, it will still work.

## Step 5: Put it back
```bash
az role assignment create --assignee-object-id "$ME" --assignee-principal-type User \
  --role "$ROLE" --scope "$FOUNDRY_ID"
```

## Step 6: Read the assignments in code
Open `infra/modules/access.bicep` and match each entry to the table in [architecture-flow.md](architecture-flow.md).
