import json

def parse(line: str) -> object:
    try:
        return json.loads(line)
    except json.JSONDecodeError:
        print("bad line:", lne)          # a typo inside the handler

parse('{"id": 3,}')
