from typing import Self
from pydantic import BaseModel, model_validator

class ChunkConfig(BaseModel):
    size: int
    overlap: int = 0

    @model_validator(mode="after")
    def overlap_below_size(self) -> Self:
        if self.overlap >= self.size:
            raise ValueError("overlap must be smaller than size")
        return self

c1 = ChunkConfig(size=200, overlap=50)
c2 = ChunkConfig(size=100, overlap=100)
