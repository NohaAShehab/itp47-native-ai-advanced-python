from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Chunk:
    doc_id: str
    index: int
    text: str
#
# c = Chunk("d1", 0, "Typed code")
# # c.index = 10 # dataclasses.FrozenInstanceError: cannot assign to field 'index'
#
# seen = {c}
# print(c in seen)
#
# # d = c
# # print(id(d))
# # print(id(c))
# # I need to create another copy from object c but need to change index
# c2 =replace(c, index=10)   # a changed copy, c is untouched
# # print(c2)
# print(c in seen, c2 in seen)
# # c.index = 5

# c.city = "fkjehgf"


@dataclass(slots=True, frozen=True)
class Chunk2:
    doc_id: str
    index: int
    text: str


ss = Chunk2("dsf", 22, "iti")
# ss.mm = "10"

print(Chunk2.__dict__)