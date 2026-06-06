"""Tests for sentiment service configuration selection."""

import pytest

from app.main import build_sentiment_service
from app.services import NeutralSentimentService


def test_build_sentiment_service_defaults_to_huggingface(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Hugging Face service should be selected by default when provider is unset."""

    captured: dict[str, object] = {}

    class FakeHuggingFaceService:
        def __init__(self, model_name: str, neutral_threshold: float) -> None:
            captured["model_name"] = model_name
            captured["neutral_threshold"] = neutral_threshold

    monkeypatch.delenv("SENTIMENT_SERVICE_PROVIDER", raising=False)
    monkeypatch.setattr("app.main.HuggingFaceSentimentService", FakeHuggingFaceService)

    service = build_sentiment_service()

    assert isinstance(service, FakeHuggingFaceService)
    assert captured == {
        "model_name": "distilbert-base-uncased-finetuned-sst-2-english",
        "neutral_threshold": 0.6,
    }


def test_build_sentiment_service_rejects_unknown_provider(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Unknown providers should fail with explicit runtime error."""

    monkeypatch.setenv("SENTIMENT_SERVICE_PROVIDER", "unknown")

    with pytest.raises(RuntimeError, match="Unsupported SENTIMENT_SERVICE_PROVIDER"):
        build_sentiment_service()


def test_build_sentiment_service_uses_huggingface_provider(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Hugging Face provider should instantiate service with env config values."""

    captured: dict[str, object] = {}

    class FakeHuggingFaceService:
        def __init__(self, model_name: str, neutral_threshold: float) -> None:
            captured["model_name"] = model_name
            captured["neutral_threshold"] = neutral_threshold

    monkeypatch.setenv("SENTIMENT_SERVICE_PROVIDER", "huggingface")
    monkeypatch.setenv("HF_SENTIMENT_MODEL", "my/fake-model")
    monkeypatch.setenv("HF_NEUTRAL_THRESHOLD", "0.73")
    monkeypatch.setattr("app.main.HuggingFaceSentimentService", FakeHuggingFaceService)

    service = build_sentiment_service()

    assert isinstance(service, FakeHuggingFaceService)
    assert captured == {"model_name": "my/fake-model", "neutral_threshold": 0.73}
