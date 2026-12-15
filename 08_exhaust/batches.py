from typing import Self

class Batches:
    def __init__(self, items: list[str], size: int) -> None:
        self.items, self.size, self.pos = items, size, 0

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> list[str]:
        if self.pos >= len(self.items):
            raise StopIteration
        batch = self.items[self.pos:self.pos + self.size]
        self.pos += self.size
        return batch
