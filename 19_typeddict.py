from typing import Literal, NotRequired, TypedDict

class Message2(object):
    __slots__ = ("name", "content", "role") # delete __dict__
    pass

# msg = Message2()
# msg.username = "noha"
###########################3
class Message(TypedDict):
    role: Literal["system", "user", "assistant"]
    content: str
    name: NotRequired[str]

print(type(Message))

history: list[Message] = [
    {"role": "system", "content": "You are helpful."},
    {"role": "user", "contnet": "Hi!"},
    {"role": "bot", "content": "Hello"},
    {"role": "assistant", "name":"abc"},
]
# print(type(history[0]).__name__, len(history))

print(type(history[0]).__name__, len(history))
