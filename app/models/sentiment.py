"""Sentiment domain models shared across API and services."""

from enum import StrEnum

from pydantic import BaseModel, Field


class SentimentLabel(StrEnum):
    """Supported sentiment labels for the application domain."""

    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"


class SentimentResult(BaseModel):
    """Normalized sentiment prediction result."""

    label: SentimentLabel
    confidence: float | None = Field(default=None, ge=0.0, le=1.0)
