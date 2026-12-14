from pydantic import BaseModel, ValidationError
from typing import Any

class Document(BaseModel):
    doc_id: str
    text: str
    views: int = 0
    # city : Any

try:
    Document.model_validate({"doc_id": "d1", "views": "many"})
except ValidationError as e:
    print(e.error_count(), "errors")
    for err in e.errors():
        print(err["loc"], err["type"], "|", err["msg"])
