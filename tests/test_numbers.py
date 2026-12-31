import pytest

from sandbox.numbers import clamp


@pytest.mark.parametrize(
    ("value", "low", "high", "expected"),
    [
        (5, 0, 10, 5),
        (-1, 0, 10, 0),
        (11, 0, 10, 10),
        (0, 0, 10, 0),
        (10, 0, 10, 10),
        (3, 3, 3, 3),
        (1.5, 1.0, 2.0, 1.5),
    ],
)
def test_clamp(value, low, high, expected):
    assert clamp(value, low, high) == expected


def test_clamp_low_greater_than_high_raises():
    with pytest.raises(ValueError, match="low must not be greater than high"):
        clamp(1, 10, 0)
