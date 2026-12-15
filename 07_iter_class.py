from typing import Self

class Batches(object):
    def __init__(self, items: list[str], size: int) -> None:
        self.items, self.size, self.pos = items, size, 0

    def __iter__(self) -> Self:
        return self
    #I need the next funciton imp, to tell me what to do --> loop over the object
    def __next__(self) -> list[str]:
        if self.pos >= len(self.items):
            raise StopIteration
            # self.
        batch = self.items[self.pos:self.pos + self.size]
        self.pos += self.size
        return batch

# for b in Batches(["a", "b", "c", "d", "e"], 2):
#     print(b)

batches = Batches(["a", "b", "c", "d", "e"], 2)
# I need to generate batches max size 2  ??
print(batches, type(batches))  # this is an object from Batches

for b in batches:
    print(b)

batches2 = Batches(["a", "b", "c", "d", "e"], 3)
print(next(batches2))