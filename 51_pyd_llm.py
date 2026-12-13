from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class Sentiment(BaseModel):
    label: Literal["positive", "negative", "neutral"]
    confidence: float = Field(ge=0, le=1)

replies = [
    '{"label": "positive", "confidence": 0.92}',
    '{"label": "Positive", "confidence": 0.92}',
    '{"label": "neutral", "confidence": 92}',
    'Sure! Here is the JSON: {"label": "negative"}',
]
for raw in replies:
    try:
        print("ok   ", Sentiment.model_validate_json(raw))
    except ValidationError as e:
        print("retry", e.errors()[0]["type"])
