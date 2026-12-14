from dataclasses import dataclass

@dataclass
class Document:
    doc_id: str
    text: str

# a = Document("d1", "Hello")
# b = Document("d1", "Hello")
# c = Document()  # raise error --> using dataclass --> implicitly define __init__
# c = Document(1, "Hello")
# #
# print(a)
# print(a == b, a is b)


##########################


@dataclass(order=True)
class Student:
    name : str
    age : int


s1 = Student("Noha", 15)
s2 = Student("Ahmed", 20)
print(s1.__dict__)

print(s1.age > s2.age )