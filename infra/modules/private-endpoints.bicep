param name string
param location string
param tags object
param vnetId string
param subnetId string
param foundryId string
param searchId string

// The Foundry resource answers on three host names, and each needs its own private zone.
var foundryZones = [
  'privatelink.cognitiveservices.azure.com'
  'privatelink.openai.azure.com'
  'privatelink.services.ai.azure.com'
]
var searchZone = 'privatelink.search.windows.net'
var zoneNames = concat(foundryZones, [searchZone])

resource zones 'Microsoft.Network/privateDnsZones@2024-06-01' = [
  for zone in zoneNames: {
    name: zone
    location: 'global'
    tags: tags
  }
]

resource links 'Microsoft.Network/privateDnsZones/virtualNetworkLinks@2024-06-01' = [
  for (zone, i) in zoneNames: {
    parent: zones[i]
    name: 'vnet'
    location: 'global'
    properties: {
      registrationEnabled: false
      virtualNetwork: { id: vnetId }
    }
  }
]

resource foundryEndpoint 'Microsoft.Network/privateEndpoints@2024-05-01' = {
  name: '${name}-ai-pe'
  location: location
  tags: tags
  properties: {
    subnet: { id: subnetId }
    privateLinkServiceConnections: [
      { name: 'foundry', properties: { privateLinkServiceId: foundryId, groupIds: ['account'] } }
    ]
  }
}

resource foundryDns 'Microsoft.Network/privateEndpoints/privateDnsZoneGroups@2024-05-01' = {
  parent: foundryEndpoint
  name: 'default'
  properties: {
    privateDnsZoneConfigs: [
      for (zone, i) in foundryZones: {
        name: replace(zone, '.', '-')
        properties: { privateDnsZoneId: zones[i].id }
      }
    ]
  }
}

resource searchEndpoint 'Microsoft.Network/privateEndpoints@2024-05-01' = {
  name: '${name}-search-pe'
  location: location
  tags: tags
  properties: {
    subnet: { id: subnetId }
    privateLinkServiceConnections: [
      { name: 'search', properties: { privateLinkServiceId: searchId, groupIds: ['searchService'] } }
    ]
  }
}

resource searchDns 'Microsoft.Network/privateEndpoints/privateDnsZoneGroups@2024-05-01' = {
  parent: searchEndpoint
  name: 'default'
  properties: {
    privateDnsZoneConfigs: [
      { name: 'search', properties: { privateDnsZoneId: zones[length(foundryZones)].id } }
    ]
  }
}
