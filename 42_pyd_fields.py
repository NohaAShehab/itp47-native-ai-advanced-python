from typing import Annotated
from pydantic import BaseModel, Field

type ModelName = Annotated[str, Field(pattern=r"^[a-z0-9-]+$")]

class ChunkConfig(BaseModel):
    size: int = Field(gt=0, le=4096)
    overlap: int = Field(default=0, ge=0)
    model: ModelName = "bert-base"

print(ChunkConfig(size=512, overlap=64))
ChunkConfig(size=0, model="BERT Base")
