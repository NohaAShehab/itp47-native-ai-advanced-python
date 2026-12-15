from collections.abc import Iterable, Iterator
from itertools import islice
#
# def read_lines(path: str) -> list :
#     with open(path) as f:
#         return f.readlines()  # return into a list   (store all file lines) # consume memory

# mydata = read_lines("./sample.txt")

def read_lines(path: str) -> Iterator[str]:
    with open(path, encoding="utf-8") as f:
        yield from f  # read from the file once needed
#
def clean(lines: Iterable[str]) -> Iterator[str]:
    return (l.strip() for l in lines if l.strip() and not l.startswith("#"))
#
def tokens(lines: Iterable[str]) -> Iterator[str]:
    for line in lines:
        yield from line.lower().rstrip(".").split()
#
stream = tokens(clean(read_lines("corpus.txt")))
print(stream)
# print(list(stream))
print(list(islice(stream, 7)))
