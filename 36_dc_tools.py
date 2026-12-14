import json
from dataclasses import asdict, astuple, dataclass, field, fields

@dataclass
class Document:
    doc_id: str
    text: str
    tags: list[str] = field(default_factory=list)

d = Document("d1", "Hello", ["intro"])
d_dict = asdict(d)
print(d_dict, type(d_dict))
d_tuple =  astuple(d)
print(d_tuple, type(d_tuple))

d_fields = fields(d)  # convert object tuo tuple of fields
print(d_fields, type(d_fields))
for f in d_fields:
    print(f.name)
# print([f.name for f in fields(d)])
# print(json.dumps(asdict(d)))
