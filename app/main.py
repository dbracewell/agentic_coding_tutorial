"""FastAPI application entrypoint."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Health check response payload."""

    status: str


app = FastAPI(title="Sentiment App API")

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
INDEX_FILE = FRONTEND_DIR / "index.html"

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/", include_in_schema=False)
def read_frontend() -> FileResponse:
    """Serve the frontend index page."""

    if not INDEX_FILE.exists():
        raise HTTPException(status_code=500, detail="Frontend index file is missing.")

    return FileResponse(INDEX_FILE)


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Return service health status."""

    return HealthResponse(status="ok")
