def mean(values: list[float]) -> float:
    if not values:
        return None
    return sum(values) / len(values)

print(mean([0.5, 0.7]))
