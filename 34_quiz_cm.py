from contextlib import suppress, ExitStack
with suppress(KeyError):
    {}["x"]
    print("A")
print("B")
with ExitStack() as s:
    s.callback(print, 1)
    s.callback(print, 2)
try:
    raise ValueError("x")
except ValueError as e:
    print(e.__cause__, e.__context__)
try:
    try:
        1 / 0
    except ZeroDivisionError:
        raise KeyError("k")
except KeyError as e:
    print(type(e.__context__).__name__)
print(issubclass(KeyboardInterrupt, Exception))
