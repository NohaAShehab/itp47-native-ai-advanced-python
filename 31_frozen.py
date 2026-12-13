from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Chunk:
    doc_id: str
    index: int
    text: str

c = Chunk("d1", 0, "Typed code")
seen = {c}                       # hashable: sets and dict keys work
c2 = replace(c, index=1)         # a changed copy, c is untouched
print(c2)
print(c in seen, c2 in seen)
c.index = 5
