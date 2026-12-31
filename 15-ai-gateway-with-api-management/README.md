# 15 AI Gateway with API Management

An AI gateway sits between applications and models. This module puts Azure API Management in front of the Foundry resource, with a token limit and usage metrics for each team.

## Why it matters
When several teams share one deployment, a single runaway script can use up the capacity for everyone. Without a gateway you cannot tell who it was.

## What you will learn
- Why limits for models are counted in tokens rather than requests
- How the gateway exchanges a caller's key for its own identity
- How to report token use per team
- How a circuit breaker reacts to a throttled model

## Code
- [`code/call_gateway.py`](code/call_gateway.py): Call the model through the gateway until the token limit answers with 429.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [16 Private Networking Capstone](../16-private-networking-capstone/README.md)
