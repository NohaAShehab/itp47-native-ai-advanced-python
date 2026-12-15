from contextlib import ExitStack

opened = []
try:
    with ExitStack() as stack:
        for p in ["a.txt", "b.txt", "missing/c.txt"]:
            opened.append(stack.enter_context(open(p, "w")))
except FileNotFoundError as e:
    print("failed:", e.filename)
print("closed:", [f.closed for f in opened])
