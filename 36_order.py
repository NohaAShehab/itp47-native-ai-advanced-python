def step() -> str:
    try:
        print("try")
        return "from try"
    except ValueError:
        print("except")
        return "from except"
    else:
        print("else")
    finally:
        print("finally")

print(step())
