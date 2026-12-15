from collections.abc import Iterator
from typing import Any

"""
model.name      bert
model.dropout   0.1
train.lr        0.0003
train.epochs    3

"""
def leaves(config: Any, path: str = "") -> Iterator[tuple[str, Any]]:

    if isinstance(config, dict):
        for key, value in config.items():
            yield from leaves(value, f"{path}{key}.")  # generator
    else:
        # print("not a dict ")
        yield path.rstrip("."), config

cfg = {"model": {"name": "bert", "dropout": 0.1},
       "train": {"lr": 3e-4, "epochs": 3}}

for key, value in leaves(cfg):
    print(f"{key:15} {value}")
print("-----")