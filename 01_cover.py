from pydantic import BaseModel, Field

class Answer(BaseModel):
    label: str
    confidence: float = Field(ge=0, le=1)

reply = '{"label": "positive", "confidence": 1.7}'
Answer.model_validate_json(reply)
