tokens: list[str] = ["the", "cat", "sat"]
vocab: dict[str, int] = {"the": 0, "cat": 1, "sat": 2}
labels: set[str] = {"pos", "neg"}
shape: tuple[int, int] = (32, 768)               # exactly two ints
vector: tuple[float, ...] = (0.1, -0.4, 0.9)     # any length

def encode(tokens: list[str], vocab: dict[str, int]) -> list[int]:
    return [vocab[t] for t in tokens]

print(encode(tokens, vocab))
shape = (32, 768, 3)
vocab["dog"] = "3"
