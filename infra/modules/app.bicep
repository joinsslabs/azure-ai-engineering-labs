param location string
param tags object
param image string
param allowedClientCidr string
param environmentId string
param registryServer string
param appIdentityId string
param appClientId string
param ingestIdentityId string
param ingestClientId string
param foundryName string
param projectName string
param searchEndpoint string
param appInsightsConnectionString string

var commonEnv = [
  { name: 'FOUNDRY_RESOURCE_NAME', value: foundryName }
  { name: 'FOUNDRY_PROJECT_NAME', value: projectName }
  { name: 'SEARCH_ENDPOINT', value: searchEndpoint }
]

resource app 'Microsoft.App/containerApps@2024-03-01' = {
  name: 'policy-assistant'
  location: location
  tags: tags
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: { '${appIdentityId}': {} }
  }
  properties: {
    environmentId: environmentId
    workloadProfileName: 'Consumption'
    configuration: {
      activeRevisionsMode: 'Single'
      registries: [{ server: registryServer, identity: appIdentityId }]
      ingress: {
        // The API has no sign-in, so it is only ever exposed to one known address range.
        external: !empty(allowedClientCidr)
        targetPort: 8000
        allowInsecure: false
        ipSecurityRestrictions: empty(allowedClientCidr)
          ? []
          : [{ name: 'lab-client', action: 'Allow', ipAddressRange: allowedClientCidr }]
      }
    }
    template: {
      containers: [
        {
          name: 'api'
          image: image
          resources: { cpu: json('0.5'), memory: '1Gi' }
          env: concat(commonEnv, [
            // Tells DefaultAzureCredential which user-assigned identity to use.
            { name: 'AZURE_CLIENT_ID', value: appClientId }
            { name: 'APPLICATIONINSIGHTS_CONNECTION_STRING', value: appInsightsConnectionString }
          ])
          probes: [
            { type: 'Startup', httpGet: { path: '/healthz', port: 8000 }, failureThreshold: 30, periodSeconds: 2 }
            { type: 'Liveness', httpGet: { path: '/healthz', port: 8000 } }
            { type: 'Readiness', httpGet: { path: '/healthz', port: 8000 } }
          ]
        }
      ]
      scale: {
        minReplicas: 0
        maxReplicas: 3
        rules: [{ name: 'http', http: { metadata: { concurrentRequests: '10' } } }]
      }
    }
  }
}

// Runs inside the environment, so it also works when Search has no public access.
resource ingest 'Microsoft.App/jobs@2024-03-01' = {
  name: 'ingest-policies'
  location: location
  tags: tags
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: { '${ingestIdentityId}': {} }
  }
  properties: {
    environmentId: environmentId
    workloadProfileName: 'Consumption'
    configuration: {
      triggerType: 'Manual'
      manualTriggerConfig: { parallelism: 1, replicaCompletionCount: 1 }
      replicaTimeout: 600
      replicaRetryLimit: 1
      registries: [{ server: registryServer, identity: ingestIdentityId }]
    }
    template: {
      containers: [
        {
          name: 'ingest'
          image: image
          command: ['python', '-m', 'azure_ai_labs.ingest']
          resources: { cpu: json('0.5'), memory: '1Gi' }
          env: concat(commonEnv, [{ name: 'AZURE_CLIENT_ID', value: ingestClientId }])
        }
      ]
    }
  }
}

output fqdn string = app.properties.configuration.ingress.fqdn
