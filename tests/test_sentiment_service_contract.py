"""Sentiment service contract tests."""

from typing import cast

from app.models.sentiment import SentimentLabel, SentimentResult
from app.services.sentiment_service import SentimentService


class DummySentimentService:
    """Minimal implementation used to validate protocol compatibility."""

    def predict(self, sentence: str) -> SentimentResult:
        """Return a deterministic neutral sentiment prediction."""

        if not sentence:
            raise ValueError("sentence must not be empty")

        return SentimentResult(label=SentimentLabel.NEUTRAL, confidence=1.0)


def test_dummy_service_satisfies_sentiment_service_protocol() -> None:
    """Implementations with the correct predict signature satisfy protocol."""

    service = DummySentimentService()

    assert isinstance(service, SentimentService)


def test_sentiment_service_protocol_returns_normalized_result() -> None:
    """Protocol consumers can rely on SentimentResult return shape."""

    service = cast(SentimentService, DummySentimentService())

    result = service.predict("This is a test sentence.")

    assert result.label == SentimentLabel.NEUTRAL
    assert result.confidence == 1.0
