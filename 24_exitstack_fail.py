from contextlib import ExitStack, suppress

opened = []
not_opened = []

with ExitStack() as stack:
    for p in ["a.txt", "missing/c.txt", "b.txt"]:
        try:
            opened.append(stack.enter_context(open(p, "w")))
        except FileNotFoundError as e:
            print("failed:", e.filename)
            not_opened.append(e.filename)

print("closed:", [f.closed for f in opened])
print(f"not opened {not_opened}")


