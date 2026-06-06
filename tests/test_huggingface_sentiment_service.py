"""Tests for HuggingFaceSentimentService."""

import pytest

from app.models import SentimentLabel
from app.services.huggingface_sentiment_service import HuggingFaceSentimentService


def test_predict_maps_positive_label() -> None:
    """Positive model output should map to positive app label."""

    service = HuggingFaceSentimentService(
        model_name="test-model",
        classifier=lambda *_args, **_kwargs: [{"label": "POSITIVE", "score": 0.95}],
    )

    result = service.predict("Great work")

    assert result.label == SentimentLabel.POSITIVE
    assert result.confidence == 0.95


def test_predict_maps_negative_label() -> None:
    """Negative model output should map to negative app label."""

    service = HuggingFaceSentimentService(
        model_name="test-model",
        classifier=lambda *_args, **_kwargs: [{"label": "NEGATIVE", "score": 0.9}],
    )

    result = service.predict("This is awful")

    assert result.label == SentimentLabel.NEGATIVE
    assert result.confidence == 0.9


def test_predict_maps_low_confidence_to_neutral() -> None:
    """Low-confidence predictions should be mapped to neutral."""

    service = HuggingFaceSentimentService(
        model_name="test-model",
        neutral_threshold=0.7,
        classifier=lambda *_args, **_kwargs: [{"label": "POSITIVE", "score": 0.55}],
    )

    result = service.predict("Not sure")

    assert result.label == SentimentLabel.NEUTRAL
    assert result.confidence == 0.55


def test_predict_rejects_empty_sentence() -> None:
    """Service should reject empty/whitespace-only input."""

    service = HuggingFaceSentimentService(
        model_name="test-model",
        classifier=lambda *_args, **_kwargs: [{"label": "POSITIVE", "score": 0.95}],
    )

    with pytest.raises(ValueError, match="sentence must not be empty"):
        service.predict("   ")


def test_predict_raises_runtime_error_on_unknown_label() -> None:
    """Unsupported model labels should fail with explicit runtime error."""

    service = HuggingFaceSentimentService(
        model_name="test-model",
        classifier=lambda *_args, **_kwargs: [{"label": "MIXED", "score": 0.88}],
    )

    with pytest.raises(RuntimeError, match="Unsupported model label"):
        service.predict("Confusing")


def test_predict_raises_runtime_error_on_inference_failure() -> None:
    """Classifier exceptions should be wrapped in RuntimeError."""

    def failing_classifier(*_args, **_kwargs):
        raise Exception("boom")

    service = HuggingFaceSentimentService(
        model_name="test-model",
        classifier=failing_classifier,
    )

    with pytest.raises(RuntimeError, match="Hugging Face inference failed"):
        service.predict("Trigger failure")


def test_constructor_validates_neutral_threshold() -> None:
    """Neutral threshold should be constrained to [0.0, 1.0]."""

    with pytest.raises(ValueError, match="neutral_threshold must be between 0.0 and 1.0"):
        HuggingFaceSentimentService(model_name="test-model", neutral_threshold=1.2)
