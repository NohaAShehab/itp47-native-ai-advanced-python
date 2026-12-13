from dataclasses import dataclass

@dataclass
class Document:
    doc_id: str
    language: str = "en"
    text: str
