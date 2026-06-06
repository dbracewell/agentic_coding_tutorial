"""Tests for sentiment service configuration selection."""

import pytest

from app.main import app, build_sentiment_service, get_sentiment_service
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


def test_get_sentiment_service_builds_once_and_caches(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Lazy accessor should build service once then reuse cached instance."""

    class FakeService:
        pass

    fake_service = FakeService()
    call_count = {"count": 0}

    def fake_builder() -> FakeService:
        call_count["count"] += 1
        return fake_service

    original_service = app.state.sentiment_service
    app.state.sentiment_service = None
    monkeypatch.setattr("app.main.build_sentiment_service", fake_builder)

    try:
        first = get_sentiment_service()
        second = get_sentiment_service()
    finally:
        app.state.sentiment_service = original_service

    assert first is fake_service
    assert second is fake_service
    assert call_count["count"] == 1
