from collections.abc import Iterable, Iterator, Sequence

def total_tokens(docs: Iterable[str]) -> int:      # any iterable is fine
    return sum(len(d.split()) for d in docs)

def middle(docs: Sequence[str]) -> str:            # needs len() and [i]
    return docs[len(docs) // 2]

def upper_all(docs: Iterable[str]) -> Iterator[str]:
    return (d.upper() for d in docs)



### generator object has no length  ===> generate the value once needed
print(total_tokens(["a b", "c"]), total_tokens({"x y z"}))
print(middle(("a", "b", "c", "d")))
print(middle(upper_all(["a", "b"])))
