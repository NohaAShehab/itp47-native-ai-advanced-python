import json
from errors import LoadError

def parse(line: str, n: int) -> object:
    try:
        return json.loads(line)
    except json.JSONDecodeError as e:
        raise LoadError("docs.jsonl", n, "invalid JSON") from e

parse('{"id": 3,}', 3)
