"""Hugging Face-backed sentiment service implementation."""

from collections.abc import Callable
from typing import Any

from transformers import pipeline

from app.models import SentimentLabel, SentimentResult
from app.services.sentiment_service import SentimentService

ClassifierCallable = Callable[..., list[dict[str, Any]]]


class HuggingFaceSentimentService(SentimentService):
    """Sentiment service powered by a Hugging Face text-classification pipeline."""

    def __init__(
        self,
        model_name: str,
        neutral_threshold: float = 0.6,
        classifier: ClassifierCallable | None = None,
    ) -> None:
        """Initialize the Hugging Face pipeline-backed service.

        Args:
            model_name: Hugging Face model identifier.
            neutral_threshold: Confidence below which result is considered neutral.
            classifier: Optional injected classifier for tests/mocking.

        Raises:
            ValueError: If neutral threshold is out of range.
            RuntimeError: If model pipeline cannot be initialized.
        """

        if not 0.0 <= neutral_threshold <= 1.0:
            raise ValueError("neutral_threshold must be between 0.0 and 1.0")

        self._model_name = model_name
        self._neutral_threshold = neutral_threshold

        if classifier is not None:
            self._classifier = classifier
            return

        try:
            self._classifier = pipeline("sentiment-analysis", model=model_name)
        except Exception as exc:  # pragma: no cover - defensive around external lib
            raise RuntimeError("Failed to initialize Hugging Face sentiment model") from exc

    def predict(self, sentence: str) -> SentimentResult:
        """Predict sentiment for a sentence using Hugging Face inference."""

        normalized_sentence = sentence.strip()
        if not normalized_sentence:
            raise ValueError("sentence must not be empty")

        try:
            predictions = self._classifier(normalized_sentence, truncation=True)
        except Exception as exc:  # pragma: no cover - defensive around external lib
            raise RuntimeError("Hugging Face inference failed") from exc

        if not predictions:
            raise RuntimeError("Hugging Face classifier returned no predictions")

        top_prediction = predictions[0]
        raw_label = str(top_prediction.get("label", "")).strip().lower()

        raw_score = top_prediction.get("score")
        confidence: float | None = float(raw_score) if isinstance(raw_score, int | float) else None

        label = self._map_label(raw_label=raw_label, confidence=confidence)
        return SentimentResult(label=label, confidence=confidence)

    def _map_label(self, raw_label: str, confidence: float | None) -> SentimentLabel:
        """Map model-specific labels into the app sentiment label set."""

        if confidence is not None and confidence < self._neutral_threshold:
            return SentimentLabel.NEUTRAL

        if raw_label in {"neutral", "neu", "label_1"}:
            return SentimentLabel.NEUTRAL

        if raw_label in {"positive", "pos", "label_2"} or "pos" in raw_label:
            return SentimentLabel.POSITIVE

        if raw_label in {"negative", "neg", "label_0"} or "neg" in raw_label:
            return SentimentLabel.NEGATIVE

        raise RuntimeError(f"Unsupported model label: {raw_label}")
