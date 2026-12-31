"""Keyless clients. Everything authenticates with Microsoft Entra ID."""

from functools import lru_cache

from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from openai import OpenAI

from .config import Settings


@lru_cache
def credential() -> DefaultAzureCredential:
    """Your `az login` locally; a managed identity in Azure. Same code for both."""
    return DefaultAzureCredential()


def openai_client(settings: Settings) -> OpenAI:
    return OpenAI(
        base_url=settings.openai_base_url,
        # Passing a callable makes the SDK refresh the token when it expires.
        api_key=get_bearer_token_provider(credential(), "https://ai.azure.com/.default"),
        timeout=60,
        max_retries=3,
    )


def search_client(settings: Settings) -> SearchClient:
    return SearchClient(settings.search_endpoint, settings.search_index, credential())


def search_index_client(settings: Settings) -> SearchIndexClient:
    return SearchIndexClient(settings.search_endpoint, credential())


def document_client(settings: Settings) -> DocumentIntelligenceClient:
    return DocumentIntelligenceClient(settings.cognitive_endpoint, credential())
