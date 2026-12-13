from pydantic import BaseModel

class Settings(BaseModel):
    threshold: float

settings = Settings.model_validate_json('{"threshold": "0.8"}')
print(settings.threshold, type(settings.threshold).__name__)

Settings.model_validate_json('{"threshold": "high"}')
