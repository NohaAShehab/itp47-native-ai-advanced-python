from pydantic import BaseModel

class Chunk(BaseModel):
    index: int
    start: int
    end: int

class Document(BaseModel):
    doc_id: str
    chunks: list[Chunk]

Document.model_validate({"doc_id": "d1", "chunks": [
    {"index": 0, "start": 0, "end": 120},
    {"index": 1, "start": 100, "end": "the end"},
]})
