from collections.abc import Generator
from inspect import getgeneratorstate

def two() -> Generator[int]:  # define the return is Generator[int] not iterator[int]
    # this will bring the stop, send function with generator
    yield 1
    yield 2


g = two()
print(getgeneratorstate(g))
print(next(g))
print(getgeneratorstate(g))
print(list(g))
print(getgeneratorstate(g))
