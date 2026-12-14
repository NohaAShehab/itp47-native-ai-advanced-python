from datetime import datetime
from pydantic import BaseModel

class Document(BaseModel):
    doc_id: str
    created: datetime
    tags: list[str] = []          # fine here: Pydantic copies defaults

d = Document.model_validate({"doc_id": "d1", "created": "2026-12-07T09:00"})
d_dump = d.model_dump()
print(d_dump)

d_dump_json = d.model_dump_json()
print(d_dump_json)
# print(d.model_dump_json())
back = Document.model_validate_json(d.model_dump_json())
print(id(back))
print(id(d))
print(back == d)
