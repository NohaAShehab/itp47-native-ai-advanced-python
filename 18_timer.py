import time
from types import TracebackType
from typing import Self



# with --> Something ---> (close the stream once ended
class Timer:
    def __init__(self, label: str) -> None:
        self.label = label

    def __enter__(self) -> Self:
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None, tb: TracebackType | None) -> None:
        self.elapsed = time.perf_counter() - self.start
        print(f"{self.label}: {self.elapsed:.2f}s")
myt = Timer("embed")
with myt  as t:
    time.sleep(0.2)
    # print(t.elapsed, "---------------------")
    print("inside this block ... the timer is working ")

print(round(t.elapsed, 1))
print("0--- the timer is closed  ")
