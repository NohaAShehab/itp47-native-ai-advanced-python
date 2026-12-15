tokens = ["the", "model", "learns"]

it = iter(tokens)              # 1. ask the iterable for an iterator
while True:
    try:
        tok = next(it)         # 2. ask the iterator for the next item
    except StopIteration:      # 3. no more items: leave the loop
        break
    print(tok.upper())
