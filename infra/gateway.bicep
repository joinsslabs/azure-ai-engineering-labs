// Module 15: Azure API Management as an AI gateway in front of the Foundry resource.
targetScope = 'resourceGroup'

param foundryName string
param appInsightsName string
param publisherEmail string
param location string = resourceGroup().location

var foundryUser = '53ca6127-db72-4b80-b1b0-d745d6d5456d'
var teams = ['team-a', 'team-b']

resource foundry 'Microsoft.CognitiveServices/accounts@2025-06-01' existing = {
  name: foundryName
}

resource appInsights 'Microsoft.Insights/components@2020-02-02' existing = {
  name: appInsightsName
}

resource apim 'Microsoft.ApiManagement/service@2024-05-01' = {
  name: 'aigw-${uniqueString(resourceGroup().id)}'
  location: location
  sku: { name: 'BasicV2', capacity: 1 }
  identity: { type: 'SystemAssigned' }
  properties: {
    publisherEmail: publisherEmail
    publisherName: 'AI platform team'
  }
}

resource gatewayRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: foundry
  name: guid(foundry.id, apim.id, foundryUser)
  properties: {
    principalId: apim.identity.principalId
    principalType: 'ServicePrincipal'
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', foundryUser)
  }
}

resource logger 'Microsoft.ApiManagement/service/loggers@2024-05-01' = {
  parent: apim
  name: 'appinsights'
  properties: {
    loggerType: 'applicationInsights'
    resourceId: appInsights.id
    credentials: { connectionString: appInsights.properties.ConnectionString }
  }
}

resource backend 'Microsoft.ApiManagement/service/backends@2024-05-01' = {
  parent: apim
  name: 'foundry'
  properties: {
    protocol: 'http'
    url: 'https://${foundryName}.openai.azure.com/openai/v1'
    circuitBreaker: {
      rules: [
        {
          name: 'throttled'
          failureCondition: {
            count: 3
            interval: 'PT1M'
            statusCodeRanges: [{ min: 429, max: 429 }, { min: 500, max: 599 }]
          }
          tripDuration: 'PT30S'
          acceptRetryAfter: true
        }
      ]
    }
  }
}

resource api 'Microsoft.ApiManagement/service/apis@2024-05-01' = {
  parent: apim
  name: 'llm'
  properties: {
    displayName: 'LLM gateway'
    path: 'llm/v1'
    protocols: ['https']
    subscriptionRequired: true
    subscriptionKeyParameterNames: { header: 'api-key', query: 'api-key' }
  }
}

resource operations 'Microsoft.ApiManagement/service/apis/operations@2024-05-01' = [
  for path in ['responses', 'chat/completions', 'embeddings']: {
    parent: api
    name: replace(path, '/', '-')
    properties: {
      displayName: path
      method: 'POST'
      urlTemplate: '/${path}'
    }
  }
]

resource policy 'Microsoft.ApiManagement/service/apis/policies@2024-05-01' = {
  parent: api
  name: 'policy'
  properties: {
    format: 'rawxml'
    value: loadTextContent('policies/llm-gateway.xml')
  }
  dependsOn: [backend, logger]
}

resource diagnostics 'Microsoft.ApiManagement/service/apis/diagnostics@2024-05-01' = {
  parent: api
  name: 'applicationinsights'
  properties: {
    loggerId: logger.id
    metrics: true // Without this, llm-emit-token-metric sends nothing.
    sampling: { samplingType: 'fixed', percentage: 100 }
  }
}

resource subscriptions 'Microsoft.ApiManagement/service/subscriptions@2024-05-01' = [
  for team in teams: {
    parent: apim
    name: team
    properties: {
      displayName: team
      scope: api.id
      state: 'active'
    }
  }
]

output gatewayName string = apim.name
output gatewayUrl string = '${apim.properties.gatewayUrl}/llm/v1'
