# Private Networking Capstone: Architecture Flow

```mermaid
flowchart LR
  you[Your IP address] -->|HTTPS| app
  subgraph vnet[Virtual network]
    app[Container Apps] --> pe1[Private endpoint: Foundry]
    app --> pe2[Private endpoint: Search]
    dns[Private DNS zones] -.resolve names.-> app
  end
  pe1 --> foundry[Foundry: public access off]
  pe2 --> search[Search: public access off]
  laptop[Laptop] -. refused .-> foundry
```

## Design decisions
- **The code does not change.** The same host names resolve to private addresses inside the network.
- **Ingestion runs as a job in the environment**, because your laptop can no longer reach the index.
- **Known gaps, stated openly.** The container registry and Application Insights still use public endpoints, protected by identity and connection string. The API still has no user sign-in. Outbound traffic from the apps is not filtered. A production design would address all four.
