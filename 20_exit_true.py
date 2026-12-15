class Swallow:
    def __enter__(self) -> None:
        pass

    def __exit__(self, exc_type, exc, tb) -> bool:
        return True                    # True: the exception disappears

with Swallow():
    print("before")
    raise ValueError("lost")
    print("never printed")
print("after: no error was raised")
