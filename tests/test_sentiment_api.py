"""Sentiment API endpoint tests."""

from fastapi.testclient import TestClient

from app.main import app, get_sentiment_service
from app.models import SentimentLabel, SentimentResult
from app.services import NeutralSentimentService, SentimentService

client = TestClient(app)


class PositiveTestService(SentimentService):
    """Test double returning positive sentiment."""

    def predict(self, sentence: str) -> SentimentResult:
        """Return a deterministic positive response for testing."""

        return SentimentResult(label=SentimentLabel.POSITIVE, confidence=0.91)


def test_sentiment_endpoint_returns_neutral_with_injected_neutral_service() -> None:
    """Endpoint should return neutral when NeutralSentimentService is configured."""

    app.state.sentiment_service = NeutralSentimentService()

    response = client.post("/api/sentiment", json={"sentence": "I like this tutorial"})

    assert response.status_code == 200
    assert response.json() == {"label": "neutral", "confidence": 1.0}


def test_sentiment_endpoint_uses_injected_service_dependency() -> None:
    """Endpoint should delegate sentiment generation to injected service."""

    app.dependency_overrides[get_sentiment_service] = lambda: PositiveTestService()

    try:
        response = client.post("/api/sentiment", json={"sentence": "This is amazing"})
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json() == {"label": "positive", "confidence": 0.91}


def test_sentiment_endpoint_rejects_missing_sentence() -> None:
    """Missing required sentence field should fail validation."""

    response = client.post("/api/sentiment", json={})

    assert response.status_code == 422


def test_sentiment_endpoint_rejects_whitespace_sentence() -> None:
    """Whitespace-only sentence should fail request validation."""

    response = client.post("/api/sentiment", json={"sentence": "   \n  "})

    assert response.status_code == 422
    assert "sentence must not be empty" in response.text
