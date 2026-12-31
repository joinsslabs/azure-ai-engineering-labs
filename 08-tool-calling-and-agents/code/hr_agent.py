"""Run the tool-calling loop as one signed-in employee. Write actions ask for approval."""

import sys

from azure_ai_labs.agent import hr_tools, run_agent
from azure_ai_labs.clients import openai_client
from azure_ai_labs.config import Settings


def approve(tool: str, arguments: dict) -> bool:
    return input(f"Allow {tool} with {arguments}? [y/N] ").strip().lower() == "y"


settings = Settings.from_env()
question = " ".join(sys.argv[1:]) or "How many leave days do I have left?"
print(
    run_agent(
        openai_client(settings), settings.chat_deployment, question, hr_tools("E-1001"), approve
    )
)
