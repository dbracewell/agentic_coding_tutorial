"""Sentiment service contract definitions."""

from typing import Protocol, runtime_checkable

from app.models.sentiment import SentimentResult


@runtime_checkable
class SentimentService(Protocol):
    """Contract for components that predict sentiment for input text."""

    def predict(self, sentence: str) -> SentimentResult:
        """Predict sentiment for a single sentence.

        Args:
            sentence: Input text to classify.

        Returns:
            Normalized sentiment prediction.
        """
