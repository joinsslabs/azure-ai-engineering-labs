# 08 Tool Calling and Agents

An agent is a model that can choose to call your functions. This module builds the loop by hand, with limits and human approval, then creates an agent hosted by Foundry Agent Service for comparison.

## Why it matters
Once a model can act, a mistake is no longer just a wrong sentence. The code around the model, not the prompt, has to decide what is allowed.

## What you will learn
- How a tool-calling loop works, step by step
- Why identity must come from the session and never from the model
- Where to require human approval
- When a hosted agent is the better choice

## Code
- [`code/foundry_agent.py`](code/foundry_agent.py): Create, call and delete a prompt agent hosted by Foundry Agent Service.
- [`code/hr_agent.py`](code/hr_agent.py): Run the tool-calling loop as one signed-in employee. Write actions ask for approval.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [09 Evaluation and Quality Gates](../09-evaluation-and-quality-gates/README.md)
