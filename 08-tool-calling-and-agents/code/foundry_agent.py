"""Create, call and delete a prompt agent hosted by Foundry Agent Service."""

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

from azure_ai_labs.clients import credential
from azure_ai_labs.config import Settings

NAME = "policy-writing-helper"

settings = Settings.from_env()
with AIProjectClient(settings.project_endpoint, credential()) as project:
    agent = project.agents.create_version(
        agent_name=NAME,
        definition=PromptAgentDefinition(
            model=settings.chat_deployment,
            instructions="Rewrite policy text in plain language. Keep every number unchanged.",
        ),
    )
    print(f"Created {agent.name} version {agent.version}")
    try:
        client = project.get_openai_client(agent_name=NAME)
        conversation = client.conversations.create()
        for message in (
            "Claims in excess of 500 EUR necessitate prior directorial authorisation.",
            "Shorter, please.",
        ):
            reply = client.responses.create(conversation=conversation.id, input=message)
            print(f"> {message}\n{reply.output_text}\n")
        client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=NAME)
        print("Deleted the agent")
