def solve(capacity: int, items: list[tuple[str, int, int]]) -> tuple[int, list[str]]:
    """Knapsack 0/1. Each object is a tuple (name, weight, value)."""
    best: list[tuple[int, list[str]]] = [(0, [])] * (capacity + 1)
    for name, weight, value in items:
        for c in range(capacity, weight - 1, -1):
            candidate = best[c - weight][0] + value
            if candidate > best[c][0]:
                best[c] = (candidate, best[c - weight][1] + [name])
    return best[capacity]
