import os
from contextlib import nullcontext, suppress
from threading import Lock
# os.remove("iti.tmp")
with suppress(FileNotFoundError):
    os.remove("iti.tmp")              # fine if it is not there
print("cache cleared")

def save(text :str, lock: Lock| None = None) -> None:
    with lock if lock else nullcontext():
        with suppress(FileNotFoundError):
            with open("data", "r") as file:
                print(file.read())
        print(f"text saved {text}")

save('Hello from iti')
print('============== Hereee ==============')


save("b", Lock())



# def save(text: str, lock: Lock | None = None) -> None:
#     with lock if lock else nullcontext():
#         print("saved", text)

# save("a")
# save("b", Lock())
