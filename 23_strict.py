def load(path):
    with open(path) as f:
        return f.read()

def word_count(path: str) -> int:
    return len(load(path).split())
