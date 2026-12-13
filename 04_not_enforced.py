def add(a: int, b: int) -> int:
    """
    this function adds two numbers
    :param a: should be integer
    :param b: should be integer
    :return: int
    """
    return a + b

print(add(3, 4))
res =  add("3", "4")
print(res, type(res))

print(type(add))
print(add.__annotations__)
