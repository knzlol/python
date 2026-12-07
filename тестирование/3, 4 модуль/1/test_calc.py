from calc import add, sub, mul, div, sub_broke
import pytest

def test_add():
    assert add(3, 5) == 8
    assert add(-3, -5) == -8
    assert add(0, 7) == 7

def test_sub():
    assert sub(10, 4) == 6
    assert sub(4, 10) == -6
    assert sub(5, 0) == 5

def test_mul():
    assert mul(3, 4) == 12
    assert mul(0, 5) == 0
    assert mul(3, -4) == -12

def test_div():
    assert div(10, 2) == 5
    with pytest.raises(ValueError):
        div(5, 0)
    with pytest.raises(ValueError):
        div(7, 0)

def test_sub_broke():
    assert sub_broke(-10, 4) == 6
    assert sub_broke(4, -10) == -6
    assert sub_broke(5, 0) == 5
