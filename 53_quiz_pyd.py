from pydantic import BaseModel, Field, ValidationError

class M(BaseModel):
    views: int = 0
    doc_id: str = "d0"
    public: bool = False
    size: int = Field(default=1, gt=0)

print(repr(M(views="42").views))
try:
    M(doc_id=7)
except ValidationError as e:
    print(e.errors()[0]["type"])
print(M(public="yes").public)
print(M(colour="red"))
print(M().model_copy(update={"size": -1}).size)
