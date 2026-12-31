"""Settings, read from environment variables (and a local .env file if present)."""

import os
from dataclasses import dataclass
from pathlib import Path


def load_env_file(path: str | Path = ".env") -> None:
    """Load KEY=VALUE lines. Variables that are already set win."""
    file = Path(path)
    if not file.is_file():
        return
    for line in file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"'))


@dataclass(frozen=True)
class Settings:
    foundry_resource: str
    foundry_project: str = ""
    chat_deployment: str = "chat"
    embedding_deployment: str = "embedding"
    search_endpoint: str = ""
    search_index: str = "policies"
    appinsights_connection_string: str = ""

    @classmethod
    def from_env(cls) -> "Settings":
        load_env_file()
        resource = os.environ.get("FOUNDRY_RESOURCE_NAME", "")
        if not resource:
            raise RuntimeError(
                "FOUNDRY_RESOURCE_NAME is not set. Run scripts/write-env.sh or copy .env.example."
            )
        return cls(
            foundry_resource=resource,
            foundry_project=os.environ.get("FOUNDRY_PROJECT_NAME", ""),
            chat_deployment=os.environ.get("CHAT_DEPLOYMENT", "chat"),
            embedding_deployment=os.environ.get("EMBEDDING_DEPLOYMENT", "embedding"),
            search_endpoint=os.environ.get("SEARCH_ENDPOINT", ""),
            search_index=os.environ.get("SEARCH_INDEX", "policies"),
            appinsights_connection_string=os.environ.get(
                "APPLICATIONINSIGHTS_CONNECTION_STRING", ""
            ),
        )

    @property
    def openai_base_url(self) -> str:
        return f"https://{self.foundry_resource}.openai.azure.com/openai/v1/"

    @property
    def cognitive_endpoint(self) -> str:
        """Endpoint for Document Intelligence and Content Safety."""
        return f"https://{self.foundry_resource}.cognitiveservices.azure.com"

    @property
    def project_endpoint(self) -> str:
        if not self.foundry_project:
            raise RuntimeError("FOUNDRY_PROJECT_NAME is not set.")
        return (
            f"https://{self.foundry_resource}.services.ai.azure.com"
            f"/api/projects/{self.foundry_project}"
        )
