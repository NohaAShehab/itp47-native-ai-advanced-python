from collections.abc import Iterator

class Corpus:
    def __init__(self, docs: list[str]) -> None:
        self.docs = docs

    def __iter__(self) -> Iterator[str]:    # a NEW iterator each call
        return iter(self.docs)

corpus = Corpus(["doc a", "doc b"])
print(corpus)
print(list(corpus))
# print(next(corpus))
# ss = iter(corpus)
# print(ss)
# print(next(ss))
# print(list(corpus))
# print(list(corpus))                         # works again
print(iter(corpus) is iter(corpus))
