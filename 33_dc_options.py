from dataclasses import dataclass, field

@dataclass(order=True, slots=True, kw_only=True)
class Run:
    val_loss: float
    name: str = field(compare=False)
    epochs: int = field(default=10, compare=False)

runs = [Run(val_loss=0.41, name="a"), Run(val_loss=0.37, name="b")]
print(min(runs))
# rr = Run(0.5, "c")
rr = Run(val_loss=0.5, name="c")
# runs[0].lr = 0.1

ss = Run(name="df", val_loss=5454)

print(runs[0])
# runs[0].lr = 0.1