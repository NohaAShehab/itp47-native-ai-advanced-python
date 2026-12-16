from contextlib import ExitStack

paths = ["shard-0.jsonl", "shard-1.jsonl", "shard-2.jsonl", "shard-3.jsonl", "shard-4.jsonl"]


with ExitStack() as stack:
    files = [stack.enter_context(open(p, "w")) for p in paths]
    stack.callback(print, "callbacks run first (last in, first out)")

    for i, f in enumerate(files):
        f.write(f'{{"shared": {i}}}\n')
    print("open:", sum(not f.closed for f in files))

print("open:", sum(not f.closed for f in files))
