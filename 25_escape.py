import json
from typing import cast, reveal_type

raw = json.loads('{"lr": 0.001}')  # Any
reveal_type(raw)
reveal_type(raw['lr'])
print(type(raw['lr']))
# print(raw)
lr = cast(float, raw["lr"])          # a promise: nobody checks it
reveal_type(lr)
#
count: int = "3"  # type: ignore[assignment]  # legacy data, ticket #42
