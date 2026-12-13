from typing import Protocol, runtime_checkable

@runtime_checkable
class Tokenizer(Protocol):
    def encode(self, text: str) -> list[int]: ...

class SplitTokenizer:
    def encode(self, text: str) -> list[str]:
        return text.split()

def count_tokens(tok: Tokenizer, text: str) -> int:
    return len(tok.encode(text))

print(count_tokens(SplitTokenizer(), "it runs anyway"))


print(isinstance(SplitTokenizer(), Tokenizer))



