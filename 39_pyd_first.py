from pydantic import BaseModel

class Document(BaseModel):
    doc_id: str
    text: str
    views: int = 0

doc = Document.model_validate({"doc_id": "d1", "text": "Hi", "views": "42"})
print(doc)
print(type(doc.views).__name__)

Document.model_validate({"doc_id": 7, "text": None})
