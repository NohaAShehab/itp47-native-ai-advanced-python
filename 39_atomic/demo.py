import os
from atomic import atomic_write

with atomic_write("chunks.jsonl") as out:
    out.write("chunk 1\nchunk 2\n")

try:
    with atomic_write("chunks.jsonl") as out:
        out.write("chunk A\n")
        # raise RuntimeError("embedding API down")
except RuntimeError:
    pass
print(open("chunks.jsonl").read().split())
left = [f for f in os.listdir() if f.endswith(".tmp")]
print("temp files left:", left)
