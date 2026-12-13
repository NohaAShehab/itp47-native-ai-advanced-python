from dataclasses import dataclass

@dataclass
class Document:
    doc_id: str
    text: str

a = Document("d1", "Hello")
b = Document("d1", "Hello")
print(a)
print(a == b, a is b)
