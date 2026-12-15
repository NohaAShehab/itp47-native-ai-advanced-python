from collections.abc import Iterator

def read_lines(path: str) -> Iterator[str]:
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield line.rstrip("\n")

lines = read_lines("corpus.txt")     # nothing is read yet
print(next(lines))
print(next(lines))
