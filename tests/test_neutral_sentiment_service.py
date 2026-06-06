"""Tests for the neutral baseline sentiment service."""

import pytest

from app.models.sentiment import SentimentLabel
from app.services.neutral_sentiment_service import NeutralSentimentService


@pytest.fixture
def service() -> NeutralSentimentService:
    """Provide a NeutralSentimentService instance."""

    return NeutralSentimentService()


def test_predict_returns_neutral_for_non_empty_sentence(
    service: NeutralSentimentService,
) -> None:
    """Non-empty input should always map to neutral sentiment."""

    result = service.predict("This app works great today!")

    assert result.label == SentimentLabel.NEUTRAL
    assert result.confidence == 1.0


def test_predict_raises_value_error_for_empty_string(
    service: NeutralSentimentService,
) -> None:
    """Empty input should be rejected explicitly."""

    with pytest.raises(ValueError, match="sentence must not be empty"):
        service.predict("")


def test_predict_raises_value_error_for_whitespace_only(
    service: NeutralSentimentService,
) -> None:
    """Whitespace-only input should also be rejected explicitly."""

    with pytest.raises(ValueError, match="sentence must not be empty"):
        service.predict("   \n\t")
