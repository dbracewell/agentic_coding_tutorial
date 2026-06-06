"""Neutral baseline sentiment service implementation."""

from app.models.sentiment import SentimentLabel, SentimentResult
from app.services.sentiment_service import SentimentService


class NeutralSentimentService(SentimentService):
    """Deterministic sentiment service that always returns neutral."""

    def predict(self, sentence: str) -> SentimentResult:
        """Return neutral sentiment for any non-empty sentence.

        Args:
            sentence: Input sentence to classify.

        Returns:
            Neutral sentiment result with full confidence.

        Raises:
            ValueError: If sentence is empty or only whitespace.
        """

        if not sentence.strip():
            raise ValueError("sentence must not be empty")

        return SentimentResult(label=SentimentLabel.NEUTRAL, confidence=1.0)
