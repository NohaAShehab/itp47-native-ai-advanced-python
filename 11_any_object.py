from typing import Any

def risky(x: Any) -> None:
    print(x.upper() )  # mypy is silent with Anytype

risky("iti")
risky(100)

def careful(x: object) -> None:
    x.upper()               # mypy complains
    if isinstance(x, str):
        print(x.upper())    # fine after the check

careful("ok")
