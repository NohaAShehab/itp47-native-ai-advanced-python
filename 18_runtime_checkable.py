from typing import Protocol, runtime_checkable

@runtime_checkable
class Tokenizer(Protocol):
    def encode(self, text: str) -> list[int]: ...

class SplitTokenizer:
    def encode(self, text: str) -> list[str]:
        return text.split()

print(isinstance(SplitTokenizer(), Tokenizer))
