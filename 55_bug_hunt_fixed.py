from dataclasses import dataclass
from pydantic import BaseModel, ConfigDict, field_validator

class Config(BaseModel):
    model_config = ConfigDict(extra="forbid")
    size: int
    overlap: int = 0

    @field_validator("size")
    @classmethod
    def positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("size must be > 0")
        return v

@dataclass(frozen=True)
class Chunk:
    doc_id: str
    text: str
    score: float = 0.0

def best(chunks: list[Chunk], doc_id: str) -> Chunk | None:
    mine = [c for c in chunks if c.doc_id == doc_id]
    if mine:
        return max(mine, key=lambda c: c.score)
    return None

print(Config.model_validate({"size": 512, "overlap": 64}))
cache = {Chunk("d1", "hi", 0.4): [0.1, 0.7]}
found = best(list(cache), "d2")
print(found.text if found else "no chunk for d2")
try:
    Config.model_validate({"size": 512, "overlapp": 64})
except Exception as e:
    print(str(e).splitlines()[1:3])
