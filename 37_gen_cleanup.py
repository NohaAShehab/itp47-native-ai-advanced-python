from collections.abc import Generator

def read_records(path: str) -> Generator[str]:
    print("open", path)
    try:
        for i in range(1_000_000):
            yield f"record {i}"
    finally:
        print("close", path)          # runs when the generator is closed

for rec in read_records("big.jsonl"):
    if rec == "record 2":
        break
print("after the loop")

g = read_records("other.jsonl")
next(g)
g.close()                             # raises GeneratorExit inside the generator
