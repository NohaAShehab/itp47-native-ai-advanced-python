import os
from contextlib import nullcontext, suppress
from threading import Lock

with suppress(FileNotFoundError):
    os.remove("cache.tmp")              # fine if it is not there
print("cache cleared")

def save(text: str, lock: Lock | None = None) -> None:
    with lock if lock else nullcontext():
        print("saved", text)

save("a")
save("b", Lock())
