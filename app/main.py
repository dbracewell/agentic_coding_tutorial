"""FastAPI application entrypoint."""

from fastapi import FastAPI
from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Health check response payload."""

    status: str


app = FastAPI(title="Sentiment App API")


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Return service health status."""

    return HealthResponse(status="ok")
