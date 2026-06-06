"""API models for sentiment analysis endpoints."""

from pydantic import BaseModel, Field, field_validator

from app.models.sentiment import SentimentLabel


class SentimentRequest(BaseModel):
    """Sentiment prediction request payload."""

    sentence: str = Field(min_length=1, description="Sentence to analyze for sentiment")

    @field_validator("sentence")
    @classmethod
    def validate_sentence(cls, value: str) -> str:
        """Reject empty/whitespace-only sentences and normalize spacing."""

        normalized_value = value.strip()

        if not normalized_value:
            raise ValueError("sentence must not be empty")

        return normalized_value


class SentimentResponse(BaseModel):
    """Sentiment prediction API response payload."""

    label: SentimentLabel
    confidence: float | None = Field(default=None, ge=0.0, le=1.0)
