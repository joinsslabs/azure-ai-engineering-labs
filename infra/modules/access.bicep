param foundryName string
param searchName string
param registryName string
param appPrincipalId string
param ingestPrincipalId string
param developerPrincipalId string
param developerPrincipalType string

// Role IDs, not names: the Foundry roles were renamed during 2026.
var foundryUser = '53ca6127-db72-4b80-b1b0-d745d6d5456d'
var searchDataReader = '1407120a-92aa-4202-b7e9-c0e197c71c8f'
var searchDataContributor = '8ebe5a00-799e-43f5-93ac-243d3dce84a7'
var searchServiceContributor = '7ca78c08-252a-4471-8644-bb5ff32d4ba0'
var acrPull = '7f951dda-4ed3-4680-a7ca-43fe172d538d'

var app = { id: appPrincipalId, type: 'ServicePrincipal' }
var ingest = { id: ingestPrincipalId, type: 'ServicePrincipal' }
var developer = empty(developerPrincipalId) ? [] : [{ id: developerPrincipalId, type: developerPrincipalType }]

var foundryGrants = concat([app, ingest], developer)
var registryGrants = [app, ingest]
var searchGrants = concat(
  [
    { principal: app, role: searchDataReader }
    { principal: ingest, role: searchServiceContributor }
    { principal: ingest, role: searchDataContributor }
  ],
  map(developer, d => { principal: d, role: searchServiceContributor }),
  map(developer, d => { principal: d, role: searchDataContributor })
)

resource foundry 'Microsoft.CognitiveServices/accounts@2025-06-01' existing = {
  name: foundryName
}

resource search 'Microsoft.Search/searchServices@2025-05-01' existing = {
  name: searchName
}

resource registry 'Microsoft.ContainerRegistry/registries@2023-07-01' existing = {
  name: registryName
}

resource foundryRoles 'Microsoft.Authorization/roleAssignments@2022-04-01' = [
  for grant in foundryGrants: {
    scope: foundry
    name: guid(foundry.id, grant.id, foundryUser)
    properties: {
      principalId: grant.id
      principalType: grant.type
      roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', foundryUser)
    }
  }
]

resource searchRoles 'Microsoft.Authorization/roleAssignments@2022-04-01' = [
  for grant in searchGrants: {
    scope: search
    name: guid(search.id, grant.principal.id, grant.role)
    properties: {
      principalId: grant.principal.id
      principalType: grant.principal.type
      roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', grant.role)
    }
  }
]

resource registryRoles 'Microsoft.Authorization/roleAssignments@2022-04-01' = [
  for grant in registryGrants: {
    scope: registry
    name: guid(registry.id, grant.id, acrPull)
    properties: {
      principalId: grant.id
      principalType: grant.type
      roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', acrPull)
    }
  }
]
