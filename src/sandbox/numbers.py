"""Number helpers."""


def clamp(value: float, low: float, high: float) -> float:
    """Limit `value` to the range from `low` to `high`; raises ValueError when low > high."""
    if low > high:
        raise ValueError("low must not be greater than high")
    return max(low, min(value, high))
