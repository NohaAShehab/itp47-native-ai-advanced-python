import json
from collections.abc import Iterator

def read_jsonl(path: str) -> Iterator[dict[str, str]]:
    f = open(path, encoding="utf-8")
    for line in f:
        try:
            yield json.loads(line)
        except Exception:
            pass

def count_lang(records: Iterator[dict[str, str]], lang: str) -> int:
    n = sum(1 for r in records if r["lang"] == lang)

records = read_jsonl("docs.jsonl")
print(len(list(records)), "records")
print(count_lang(records, "en"), "english")
