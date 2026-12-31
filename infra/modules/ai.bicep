param name string
param location string
param tags object
param chatModel object
param chatCapacity int
param embeddingCapacity int

@allowed(['Enabled', 'Disabled'])
param publicNetworkAccess string

resource foundry 'Microsoft.CognitiveServices/accounts@2025-06-01' = {
  name: '${name}-ai'
  location: location
  tags: tags
  kind: 'AIServices'
  sku: { name: 'S0' }
  identity: { type: 'SystemAssigned' }
  properties: {
    allowProjectManagement: true
    customSubDomainName: '${name}-ai'
    disableLocalAuth: true // No API keys: Microsoft Entra ID only.
    publicNetworkAccess: publicNetworkAccess
    networkAcls: { defaultAction: publicNetworkAccess == 'Enabled' ? 'Allow' : 'Deny' }
  }
}

resource project 'Microsoft.CognitiveServices/accounts/projects@2025-06-01' = {
  parent: foundry
  name: 'policy-assistant'
  location: location
  tags: tags
  identity: { type: 'SystemAssigned' }
  properties: {}
}

resource chat 'Microsoft.CognitiveServices/accounts/deployments@2025-06-01' = {
  parent: foundry
  name: 'chat'
  sku: {
    name: 'GlobalStandard'
    capacity: chatCapacity
  }
  properties: {
    model: {
      format: 'OpenAI'
      name: chatModel.name
      version: chatModel.version
    }
    // Upgrades are a deliberate change that goes through the evaluation gate.
    versionUpgradeOption: 'NoAutoUpgrade'
  }
  dependsOn: [project]
}

resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2025-06-01' = {
  parent: foundry
  name: 'embedding'
  sku: {
    name: 'GlobalStandard'
    capacity: embeddingCapacity
  }
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-small'
      version: '1'
    }
    versionUpgradeOption: 'NoAutoUpgrade'
  }
  // Model deployments on one account must be created one at a time.
  dependsOn: [chat]
}

resource search 'Microsoft.Search/searchServices@2025-05-01' = {
  name: '${name}-search'
  location: location
  tags: tags
  sku: { name: 'basic' }
  identity: { type: 'SystemAssigned' }
  properties: {
    replicaCount: 1
    partitionCount: 1
    semanticSearch: 'free'
    disableLocalAuth: true
    publicNetworkAccess: publicNetworkAccess
  }
}

output foundryId string = foundry.id
output foundryName string = foundry.name
output projectName string = project.name
output searchId string = search.id
output searchName string = search.name
output searchEndpoint string = 'https://${search.name}.search.windows.net'
