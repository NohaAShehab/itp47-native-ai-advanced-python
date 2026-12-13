from collections.abc import Callable
from typing import reveal_type

class Batch[T]:
    """
        this class is used to represent a batch of items.
        init accept list of items from T type
        the first ? return the first item in the batch
        map ? return the mapped item
    """
    def __init__(self, items: list[T]) -> None:
        self.items = items

    def first(self) -> T:
        return self.items[0]

    def map[R](self, fn: Callable[[T], R]) -> "Batch[R]":
        """
        this function return with the mapped item according to fn callable

        :param fn:
        :return:
        """
        return Batch([fn(x) for x in self.items])

texts = Batch(["hi there", "typed python"])
# length = texts.map(len)
# print(length)
# reveal_type(length)
# print(length.items)

upper_text = texts.map(str.upper)
print(upper_text)
print(upper_text.items)