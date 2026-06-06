"""Integration tests for frontend + API sentiment flow."""

from fastapi.testclient import TestClient

from app.main import app, get_sentiment_service
from app.models import SentimentLabel, SentimentResult
from app.services import SentimentService


class PositiveIntegrationService(SentimentService):
    """Integration test service that always returns positive sentiment."""

    def predict(self, sentence: str) -> SentimentResult:
        """Return deterministic positive prediction for test flow."""

        return SentimentResult(label=SentimentLabel.POSITIVE, confidence=0.88)


class FailingIntegrationService(SentimentService):
    """Integration test service that simulates backend inference failure."""

    def predict(self, sentence: str) -> SentimentResult:
        """Raise runtime error to validate failure handling path."""

        raise RuntimeError("simulated inference failure")


def test_api_sentiment_success_contract_with_overridden_service() -> None:
    """API should return stable sentiment contract for successful prediction."""

    client = TestClient(app)
    app.dependency_overrides[get_sentiment_service] = lambda: PositiveIntegrationService()

    try:
        response = client.post("/api/sentiment", json={"sentence": "I love this"})
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json() == {"label": "positive", "confidence": 0.88}


def test_api_sentiment_invalid_input_returns_422() -> None:
    """API should reject invalid/whitespace-only sentence input."""

    client = TestClient(app)
    response = client.post("/api/sentiment", json={"sentence": " \n\t "})

    assert response.status_code == 422
    assert "sentence must not be empty" in response.text


def test_api_sentiment_backend_failure_returns_500() -> None:
    """API should surface backend service failures as HTTP 500 responses."""

    client = TestClient(app, raise_server_exceptions=False)
    app.dependency_overrides[get_sentiment_service] = lambda: FailingIntegrationService()

    try:
        response = client.post("/api/sentiment", json={"sentence": "trigger failure"})
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 500


def test_frontend_and_static_assets_are_served_with_api_wiring() -> None:
    """Root page and static JS should be served with backend API integration hooks."""

    client = TestClient(app)

    root_response = client.get("/")
    js_response = client.get("/static/app.js")

    assert root_response.status_code == 200
    assert "id=\"sentiment-result\"" in root_response.text
    assert "src=\"/static/app.js\"" in root_response.text

    assert js_response.status_code == 200
    assert "fetch(\"/api/sentiment\"" in js_response.text
