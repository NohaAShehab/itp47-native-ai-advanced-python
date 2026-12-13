from typing import Final, Literal

type Split = Literal["train", "val", "test"]   # annotation is not a list
MAX_LEN: Final = 512

def data_path(split: Split) -> str:
    if split in ["train", "val", "test"] :
        return f"data/{split}.jsonl"
    else:
        raise ValueError(f"Unknown split: {split}")

print(data_path("train"))
print(data_path("training"))
# MAX_LEN = 1024
