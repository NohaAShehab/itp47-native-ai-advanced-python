from dataclasses import dataclass
from pydantic import BaseModel

@dataclass(frozen=True)
class C:
    index: int

class M(BaseModel):
    views: int

try:
    C(0).index = 5  # type: ignore[misc]
except Exception as e:
    print(type(e).__name__)
print(repr(M(views="42").views))  # type: ignore[arg-type]
m = map(str.upper, ["a", "b"])
print(list(m), list(m))
print(list(zip([1, 2, 3], "ab")))
