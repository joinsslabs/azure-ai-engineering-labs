// Azure AI Engineering Labs: the whole platform in one template.
// Deploy at resource-group scope. Safe to re-run: it converges on the same state.
targetScope = 'resourceGroup'

@description('Short lowercase prefix used in resource names.')
@minLength(3)
@maxLength(10)
param prefix string = 'ailabs'

param location string = resourceGroup().location

@description('Object ID of the person who runs the labs. Leave empty to skip the assignments.')
param developerPrincipalId string = ''

@allowed(['User', 'Group', 'ServicePrincipal'])
param developerPrincipalType string = 'User'

@description('Chat model. Check the retirement schedule and regional availability before changing it.')
param chatModel object = {
  name: 'gpt-6-luna'
  version: '2026-09-22'
}

@description('Model capacity in thousands of tokens per minute.')
param chatCapacity int = 30
param embeddingCapacity int = 30

@description('Image to run, for example <registry>.azurecr.io/assistant:1.0. Empty skips the app.')
param containerImage string = ''

@description('CIDR allowed to call the app, for example 203.0.113.7/32. Empty keeps it internal.')
param allowedClientCidr string = ''

@description('Disable public access to Foundry and Search and reach them by private endpoint.')
param privateNetworking bool = false

var suffix = uniqueString(resourceGroup().id)
var name = '${prefix}-${suffix}'
var tags = { project: 'azure-ai-engineering-labs' }

module network 'modules/network.bicep' = if (privateNetworking) {
  name: 'network'
  params: {
    name: name
    location: location
    tags: tags
  }
}

module ai 'modules/ai.bicep' = {
  name: 'ai'
  params: {
    name: name
    location: location
    tags: tags
    chatModel: chatModel
    chatCapacity: chatCapacity
    embeddingCapacity: embeddingCapacity
    publicNetworkAccess: privateNetworking ? 'Disabled' : 'Enabled'
  }
}

module endpoints 'modules/private-endpoints.bicep' = if (privateNetworking) {
  name: 'private-endpoints'
  params: {
    name: name
    location: location
    tags: tags
    vnetId: network!.outputs.vnetId
    subnetId: network!.outputs.endpointSubnetId
    foundryId: ai.outputs.foundryId
    searchId: ai.outputs.searchId
  }
}

module platform 'modules/platform.bicep' = {
  name: 'platform'
  params: {
    name: name
    registryName: replace(name, '-', '')
    location: location
    tags: tags
    infrastructureSubnetId: privateNetworking ? network!.outputs.appsSubnetId : ''
  }
}

module access 'modules/access.bicep' = {
  name: 'access'
  params: {
    foundryName: ai.outputs.foundryName
    searchName: ai.outputs.searchName
    registryName: platform.outputs.registryName
    appPrincipalId: platform.outputs.appPrincipalId
    ingestPrincipalId: platform.outputs.ingestPrincipalId
    developerPrincipalId: developerPrincipalId
    developerPrincipalType: developerPrincipalType
  }
}

module app 'modules/app.bicep' = if (!empty(containerImage)) {
  name: 'app'
  params: {
    location: location
    tags: tags
    image: containerImage
    allowedClientCidr: allowedClientCidr
    environmentId: platform.outputs.environmentId
    registryServer: platform.outputs.registryServer
    appIdentityId: platform.outputs.appIdentityId
    appClientId: platform.outputs.appClientId
    ingestIdentityId: platform.outputs.ingestIdentityId
    ingestClientId: platform.outputs.ingestClientId
    foundryName: ai.outputs.foundryName
    projectName: ai.outputs.projectName
    searchEndpoint: ai.outputs.searchEndpoint
    appInsightsConnectionString: platform.outputs.appInsightsConnectionString
  }
  // The identities need their roles before the first image pull.
  dependsOn: [access]
}

output foundryName string = ai.outputs.foundryName
output projectName string = ai.outputs.projectName
output searchName string = ai.outputs.searchName
output searchEndpoint string = ai.outputs.searchEndpoint
output registryName string = platform.outputs.registryName
output appInsightsName string = platform.outputs.appInsightsName
output appInsightsConnectionString string = platform.outputs.appInsightsConnectionString
output appFqdn string = empty(containerImage) ? '' : app!.outputs.fqdn
