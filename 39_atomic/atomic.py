import os
from collections.abc import Iterator
from contextlib import contextmanager
from typing import TextIO

@contextmanager
def atomic_write(path: str) -> Iterator[TextIO]:
    tmp = path + ".tmp"
    f = open(tmp, "w", encoding="utf-8")
    try:
        yield f
        f.close()
        os.replace(tmp, path)          # all or nothing
    except BaseException:
        f.close()
        os.remove(tmp)
        raise
