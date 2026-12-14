from typing import Literal
from pydantic import BaseModel, Field

class Sentiment(BaseModel):
    label: Literal["positive", "negative", "neutral"]
    confidence: float = Field(ge=0, le=1)

schema = Sentiment.model_json_schema()
print(schema)
print(schema["required"])
print(schema["properties"])
# print(schema["properties"]["label"])
# print(schema["properties"]["confidence"])
