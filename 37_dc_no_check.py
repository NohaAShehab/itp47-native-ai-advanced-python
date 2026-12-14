import json
from dataclasses import dataclass

@dataclass
class Document:
    doc_id: str
    text: str

row = json.loads('{"doc_id": 7, "text": null}')
print(row)
doc = Document(**row)
print(doc)
print(len(doc.text))
