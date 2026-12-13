def f(x=[]):
    x.append(1)
    return x
f()
print(f())
print({"lr": 0.1}.get("epochs"))
class P: pass
print(P() == P())
for expr in ['"3" + 4', 'int("3.5")']:
    try:
        eval(expr)
    except Exception as e:
        print(type(e).__name__, e)
