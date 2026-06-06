"""FastAPI application entrypoint."""

from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.models import SentimentRequest, SentimentResponse
from app.services import NeutralSentimentService, SentimentService


class HealthResponse(BaseModel):
    """Health check response payload."""

    status: str


app = FastAPI(title="Sentiment App API")

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
INDEX_FILE = FRONTEND_DIR / "index.html"

app.state.sentiment_service = NeutralSentimentService()

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


def get_sentiment_service() -> SentimentService:
    """Return the configured sentiment service instance."""

    return app.state.sentiment_service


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
