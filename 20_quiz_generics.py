from typing import Protocol, TypedDict, reveal_type

def first[T](items: list[T]) -> T:
    return items[0]

reveal_type(first([1.5, 2.5]))

class Tokenizer(Protocol):
    def encode(self, text: str) -> list[int]: ...

class Msg(TypedDict):
    role: str

m: Msg = {"role": "user"}
print(type(m).__name__)
for check in ["isinstance([1], list[int])", "isinstance(object(), Tokenizer)"]:
    try:
        eval(check)
    except TypeError as e:
        print("TypeError:", e)
