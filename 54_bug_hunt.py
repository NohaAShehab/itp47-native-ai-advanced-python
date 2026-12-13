from dataclasses import dataclass
from pydantic import BaseModel, field_validator

class Config(BaseModel):
    size: int
    overlap: int = 0
    @field_validator("size")
    @classmethod
    def positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("size must be > 0")
@dataclass
class Chunk:
    doc_id: str
    text: str
    score: float = 0.0
def best(chunks: list[Chunk], doc_id: str) -> Chunk:
    mine = [c for c in chunks if c.doc_id == doc_id]
    if mine:
        return max(mine, key=lambda c: c.score)
print(Config.model_validate({"size": 512, "overlapp": 64}))
cache = {Chunk("d1", "hi", 0.4): [0.1, 0.7]}
print(best(list(cache), "d2").text)
