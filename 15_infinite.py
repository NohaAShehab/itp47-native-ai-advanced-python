from collections.abc import Iterator
from itertools import islice

def ids(prefix: str) -> Iterator[str]:
    n = 0
    while True:                       # never ends on its own
        yield f"{prefix}-{n:04d}"
        n += 1

gen = ids("chunk")
print(gen)
print(next(gen), next(gen))
print(list(islice(gen, 3)))
print(list(zip(["a", "b"], ids("doc"))))
