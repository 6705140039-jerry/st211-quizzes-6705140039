import pytest
from discount import apply_discount

@pytest.mark.parametrize("price,percent,expected", [
    (100, 0, 100),
    (100, 50, 50),
    (100, 100, 0),
    (200, 25, 150),
    (80, 10, 72),
])
def test_discount_calculation(price, percent, expected):
    assert apply_discount(price, percent) == pytest.approx(expected)

@pytest.mark.parametrize("bad_percent", [-1, -50, 101, 200])
def test_invalid_percent_raises(bad_percent):
    with pytest.raises(ValueError, match="Percent must be 0-100"):
        apply_discount(100, bad_percent)
