import os
from collections.abc import Iterator
from contextlib import contextmanager

@contextmanager
def working_dir(path: str) -> Iterator[str]:
    old = os.getcwd()  # the place we start running python script from
    os.chdir(path) # change dir...               # __enter__
    print("changed to", os.getcwd())
    try:
        yield path        # the body of the with block runs here
    except RuntimeError as e:
        print("---- cannot change to ------")
    finally:
        os.chdir(old)                  # __exit__, even on error

os.makedirs("noprem", exist_ok=True)
try:
    with working_dir("noprem"):
        print("hereeeeeeeeee", os.path.basename(os.getcwd()))
        # raise RuntimeError("training crashed")
except RuntimeError as e:
    print(e, "| back in", os.path.basename(os.getcwd()))
print("-----------------------")