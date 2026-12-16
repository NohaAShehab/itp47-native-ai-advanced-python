import json
from errors import LoadError
# I have issue in the script
def parse(line: str, n: int) -> object:
    try:
        return json.loads(line)
    except json.JSONDecodeError as e:
        print(e)
        # I need send the exception to my customized exception class
        raise LoadError("docs.jsonl", n, "invalid JSON") from e

parse('{"id": 3,}', 3)
