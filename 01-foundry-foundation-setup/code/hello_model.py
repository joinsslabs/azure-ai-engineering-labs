"""Send one request to the chat deployment."""

from azure_ai_labs.clients import openai_client
from azure_ai_labs.config import Settings

settings = Settings.from_env()
response = openai_client(settings).responses.create(
    model=settings.chat_deployment,
    input="In one sentence, what is a model deployment?",
    store=False,
)
print(response.output_text)
print(f"Tokens: {response.usage.input_tokens} in, {response.usage.output_tokens} out")
