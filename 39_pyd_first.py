from pydantic import BaseModel
class Test:
    pass

# t = Test()
# t.name ='py'
class Document(BaseModel):
    doc_id: str
    text: str
    views: int = 0

print(Document)
print(Test)

# dd = Document("41", 'hello', 1000)
dd = Document(doc_id="41", text='hello', views=1000)
dd2 = Document(doc_id="41", text='hello', views="1000")
print(dd2.__dict__)


doc = Document.model_validate({"doc_id": "d1", "text": "Hi", "views": "42"})

# doc.city = "Cairo"
print(doc)
print(type(doc.views).__name__)
# print(type(doc.views).__name__)

# doc3 = Document.model_validate({"doc_id": 7, "text": None})

doc3 =  Document(doc_id=100, text="hello")

print("helllooo")
