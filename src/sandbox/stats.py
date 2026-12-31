"""Statistics helpers."""


def mean(values: list[float]) -> float:
    """Arithmetic mean of `values`; raises ValueError when empty."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)
