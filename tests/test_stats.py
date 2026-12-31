import pytest

from sandbox.stats import mean


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3], 2.0),
        ([5], 5.0),
        ([1.5, 2.5], 2.0),
        ([-1, 1], 0.0),
    ],
)
def test_mean(values, expected):
    assert mean(values) == expected


def test_mean_empty_raises():
    with pytest.raises(ValueError, match="values must not be empty"):
        mean([])
