

class Swallow:
    def __enter__(self) -> None:
        print("process started ......")
    # NEVER DO THIS
    def __exit__(self, exc_type, exc, tb) -> bool:
        print(exc_type, exc, tb)
        print("process finished ......")
        return True                    # True: the exception disappears

ss= Swallow()
with ss :
    print("------------------------------")
    raise TypeError("----- type error here -----")
    print("--- error will never printed -----")



# with Swallow():
#     print("before")
#     raise ValueError("lost")
#     print("never printed")
# print("after: no error was raised")
