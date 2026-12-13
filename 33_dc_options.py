from dataclasses import dataclass, field

@dataclass(order=True, slots=True, kw_only=True)
class Run:
    val_loss: float
    name: str = field(compare=False)
    epochs: int = field(default=10, compare=False)

runs = [Run(val_loss=0.41, name="a"), Run(val_loss=0.37, name="b")]
print(min(runs))
Run(0.5, "c")
runs[0].lr = 0.1
