from pydantic import BaseModel, ConfigDict

class Message(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)
    role: str
    content: str
    tokens: int

m = Message(role="user", content="Hi", tokens=3)
Message(role="user", content="Hi", tokens=3, temprature=1)
