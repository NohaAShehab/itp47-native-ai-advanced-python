def find_label(labels: dict[int, str], idx: int) -> str | None:
    return labels.get(idx)

labels = {0: "neg", 1: "pos"}
name = find_label(labels, 2)
if name is None:
    print("unknown label")
else:
    print(name.upper())
