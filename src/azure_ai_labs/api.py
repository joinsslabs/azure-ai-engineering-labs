"""HTTP API for the assistant."""

import logging

from fastapi import FastAPI, HTTPException
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from pydantic import BaseModel, Field

from .config import Settings
from .rag import RagPipeline, build_pipeline
from .safety import PromptAttackDetected
from .telemetry import configure_telemetry

log = logging.getLogger("azure_ai_labs")


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=2000)


class Citation(BaseModel):
    source: str
    heading: str


class AskResponse(BaseModel):
    answer: str
    answerable: bool
    citations: list[Citation]


def create_app(pipeline: RagPipeline | None = None) -> FastAPI:
    telemetry_on = False
    if pipeline is None:
        settings = Settings.from_env()
        telemetry_on = configure_telemetry(settings)
        pipeline = build_pipeline(settings)

    app = FastAPI(title="Harbor Outfitters policy assistant")

    @app.get("/healthz")
    def healthz() -> dict:
        # Deliberately does not call Azure: a throttled model must not restart the container.
        return {"status": "ok"}

    @app.post("/ask")
    def ask(request: AskRequest) -> AskResponse:
        try:
            answer = pipeline.ask(request.question)
        except PromptAttackDetected as error:
            log.warning("Blocked request: attack detected in %s", error.where)
            raise HTTPException(400, "The request was blocked by the safety filter.") from error
        except Exception as error:
            log.exception("Request failed")
            raise HTTPException(503, "The assistant is unavailable. Try again shortly.") from error
        return AskResponse(
            answer=answer.text,
            answerable=answer.answerable,
            citations=[Citation(source=p.source, heading=p.heading) for p in answer.citations],
        )

    if telemetry_on:
        FastAPIInstrumentor.instrument_app(app, excluded_urls="healthz")
    return app
