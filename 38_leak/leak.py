def count_lines(path: str) -> int:
    f = open(path, encoding="utf-8")
    return sum(1 for _ in f)

print(count_lines("corpus.txt"))
