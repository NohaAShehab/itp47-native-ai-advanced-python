from dataclasses import dataclass, field

@dataclass
class Document:
    doc_id: str
    text: str
    language: str = "en"
    tags: list[str] = field(default_factory=list)

a = Document("d1", "Hello")
b = Document("d2", "Bonjour", language="fr")
a.tags.append("draft")
print(a)
print(b)
