import json
from dataclasses import asdict, astuple, dataclass, field, fields

@dataclass
class Document:
    doc_id: str
    text: str
    tags: list[str] = field(default_factory=list)

d = Document("d1", "Hello", ["intro"])
print(asdict(d))
print(astuple(d))
print([f.name for f in fields(d)])
print(json.dumps(asdict(d)))
