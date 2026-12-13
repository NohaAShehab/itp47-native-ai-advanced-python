class Document:
    def __init__(self, doc_id: str, text: str) -> None:
        self.doc_id = doc_id
        self.text = text

    def __repr__(self) -> str:
        return (f"Document(doc_id={self.doc_id!r}, "
                f"text={self.text!r})")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Document):
            return NotImplemented
        return ((self.doc_id, self.text)
                == (other.doc_id, other.text))

a = Document("d1", "Hello")
print(a, a == Document("d1", "Hello"))
