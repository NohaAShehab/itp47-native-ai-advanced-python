from collections.abc import Sequence
from typing import reveal_type
#
def first[T](items: Sequence[T]) -> T:
    print(f"items is {items}")
    return items[0]

print(first([12, 555]))

print(first(["a", "b", "c"]))
print(first("noha"))

reveal_type(first([3, 1, 2]))
reveal_type(first("abc"))
reveal_type([3, 1, 2, "rr"])
# print(first(324324))
#
def batched[T](items: list[T], size: int) -> list[list[T]]:
    return [items[i:i + size] for i in range(0, len(items), size)]


reveal_type(batched(["a", "b", "c"], 2))
print(batched(["a", "b", "c", "d", "e", "f", "g"], 2))
