from typing import Protocol

class Tokenizer(Protocol):
    def encode(self, text: str) -> list[int]: ...

class WordTokenizer:                    # no base class
    def encode(self, text: str) -> list[int]:
        return [len(w) for w in text.split()]

    def decode(self):
        return ("-----")

class CharTokenizer:                    # no base class
    def encode(self, text: str) -> list[int]:
        return [ord(c) for c in text]

def count_tokens(tok :Tokenizer , text: str) -> int:
    return len(tok.encode(text))

print(count_tokens(WordTokenizer(), "typed code is clear"))
print(count_tokens(CharTokenizer(), "hi"))

class Test:
    pass

print(count_tokens(Test(), "hi"))
