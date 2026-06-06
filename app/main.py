"""FastAPI application entrypoint."""

import os
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.models import SentimentRequest, SentimentResponse
from app.services import (
    HuggingFaceSentimentService,
    NeutralSentimentService,
    SentimentService,
)


class HealthResponse(BaseModel):
    """Health check response payload."""

    status: str


app = FastAPI(title="Sentiment App API")

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
INDEX_FILE = FRONTEND_DIR / "index.html"



def build_sentiment_service() -> SentimentService:
    """Build sentiment service based on environment configuration."""

    provider = os.getenv("SENTIMENT_SERVICE_PROVIDER", "huggingface").strip().lower()

    if provider == "neutral":
        return NeutralSentimentService()

    if provider == "huggingface":
        model_name = os.getenv(
            "HF_SENTIMENT_MODEL",
            "distilbert-base-uncased-finetuned-sst-2-english",
        ).strip()
        neutral_threshold = float(os.getenv("HF_NEUTRAL_THRESHOLD", "0.6"))

        return HuggingFaceSentimentService(
            model_name=model_name,
            neutral_threshold=neutral_threshold,
        )

    raise RuntimeError(f"Unsupported SENTIMENT_SERVICE_PROVIDER: {provider}")


app.state.sentiment_service = None

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


def get_sentiment_service() -> SentimentService:
    """Return the configured sentiment service instance."""

    service = app.state.sentiment_service
    if service is None:
        service = build_sentiment_service()
        app.state.sentiment_service = service

    return service


@app.get("/", include_in_schema=False)
def read_frontend() -> FileResponse:
    """Serve the frontend index page."""

    if not INDEX_FILE.exists():
        raise HTTPException(status_code=500, detail="Frontend index file is missing.")

    return FileResponse(INDEX_FILE)


@app.post("/api/sentiment", response_model=SentimentResponse)
def analyze_sentiment(
    request: SentimentRequest,
    sentiment_service: SentimentService = Depends(get_sentiment_service),
) -> SentimentResponse:
    """Analyze sentiment for the provided sentence."""

    try:
        result = sentiment_service.predict(request.sentence)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return SentimentResponse(label=result.label, confidence=result.confidence)


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Return service health status."""

    return HealthResponse(status="ok")
