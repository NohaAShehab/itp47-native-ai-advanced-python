import os
from collections.abc import Iterator
from contextlib import contextmanager

@contextmanager
def working_dir(path: str) -> Iterator[str]:
    old = os.getcwd()
    os.chdir(path)                     # __enter__
    try:
        yield path                     # the body of the with block runs here
    finally:
        os.chdir(old)                  # __exit__, even on error

os.makedirs("runs", exist_ok=True)
try:
    with working_dir("runs"):
        print(os.path.basename(os.getcwd()))
        raise RuntimeError("training crashed")
except RuntimeError as e:
    print(e, "| back in", os.path.basename(os.getcwd()))
