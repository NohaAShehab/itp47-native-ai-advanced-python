class Report:
    def __enter__(self) -> None:
        print("enter")

    def __exit__(self, exc_type, exc, tb) -> bool:
        print("exit with", exc_type.__name__ if exc_type else None)
        return False                   # False: let the exception go on
#
# with Report():
#     print("working")
with Report():
    print(1 / 0)
