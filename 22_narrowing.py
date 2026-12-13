from typing import reveal_type

def describe(value: int | str | None) -> str:
    reveal_type(value)
    if value is None:
        return "missing"
    elif isinstance(value, int):
        return f"number {value + 1}"
    elif isinstance(value, str):
        return value.upper()
    else:
        return "Not matched value"

print(describe(["iti"]))