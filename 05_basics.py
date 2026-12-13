model_name: str = "bert-base"
max_tokens: int = 512
temperature: float = 0.7

def tokenize(text: str, lower: bool = True) -> list[str]:
    if lower:
        text = text.lower()
    return text.split()

def log(message: str) -> None:
    print(f"[{model_name}] {message}")

res = tokenize("Hello Typed World")
print(res)
test = str(res)

log(str(res))
