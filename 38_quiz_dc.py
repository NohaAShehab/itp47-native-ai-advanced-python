from dataclasses import dataclass

@dataclass
class P:
    x: int

@dataclass(frozen=True)
class F:
    x: int

print(P(1) == P(1))
print(P("1"))
for code in ["{P(1)}", "F(1).__setattr__('x', 2)"]:
    try:
        eval(code)
    except Exception as e:
        print(type(e).__name__ + ":", e)
