"""Export traces to Application Insights when a connection string is configured."""

from azure.monitor.opentelemetry import configure_azure_monitor

from .config import Settings


def configure_telemetry(settings: Settings) -> bool:
    if not settings.appinsights_connection_string:
        return False
    configure_azure_monitor(
        connection_string=settings.appinsights_connection_string,
        # The app is instrumented explicitly in api.py, so do not patch FastAPI as well.
        instrumentation_options={"fastapi": {"enabled": False}},
    )
    return True
