# recap on type hints
"""
pure python ignore type hints

---
adding type hints
1- for clear description for you code
2- with mypy --> you can detect the code issues before running as it
compares each line aganist the type hints you define and mention the gaps
in the code 

"""
#
# def say_hi(name: str) -> str :
#     print(f"Hello {name}")
#     val = 10
#     if isinstance(val, str):
#         return val
#     else:
#         raise TypeError('return must be str')
#
# say_hi("Eman")

########################
# values vs functions

mood = "Happy"


def sum_num(num1 : int, num2 : int) -> int:
    """
    this function will return sum of num1 and num2
    :param num1: int
    :param num2: int
    :return:
    """
    return num1 + num2


class Student:
    pass

#
# print(isinstance(Student, object))
# print(isinstance(sum_num, object))
# print(isinstance(mood, object))
#
# print(type(sum_num))
#
# print(type(Student))
#
# s = Student()
# print(type(s))

# class Course(object):
#     pass
#
# c = Course()   # call default construct object address --> in self (c)


###### protocol

# class Car:
#     def move(self, speed : int):
#         print(f"Car is moving at speed {speed}")
#
#
# class Animal:
#     def move(self, speed : int):
#         print(f"Animal is moving at speed {speed}")
#
#
#
# def test_moving(items: []):
#     for item in items:
#         try:
#             item.move(10)
#         except Exception as e:
#             print(f"Moving is not supported {item}")
#
#
#
#
#
# c =  Car()
# a = Animal()
#
# test_moving([a, c, 10, "iti"])


#######
# class Car:
#     __slots__ = ["model", "year", "color"]
#
#     def __str__(self) -> str:
#         return f"{self.model} {self.year} {self.color}"
#
#
#
#
# myc = Car()
#
# myc.color = "blue"
# myc.year = 2020
# myc.model = "BMW"
#
# print(myc)
#




class HomeWork:
    def __init__(self, details):
        self.details = details

    # when you implement __eq__ --> object is not hashable
    def __eq__(self, other: HomeWork):
        if isinstance(other, HomeWork):
            if self.details == other.details:
                return True
        return False

    def __hash__(self) -> int:
        # any content added here
        return 110


h = HomeWork("solving lab01")
m = h
print(m==h)

t = HomeWork("solving lab01")

print(t==h )

mys = {t, h }












