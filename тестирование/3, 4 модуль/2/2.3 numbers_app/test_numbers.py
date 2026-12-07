import pytest
from numbers_logic import transform_numbers




def test_valid_first_greater():
    assert transform_numbers(8, 3) == (8, 8)


def test_valid_second_greater():
    assert transform_numbers(4, 10) == (10, 10)


def test_valid_equal_positive():
    assert transform_numbers(5, 5) == (0, 0)


def test_valid_negative_numbers():
    assert transform_numbers(-7, -2) == (-2, -2)


def test_valid_equal_zeros_and_type_error():
    assert transform_numbers(0, 0) == (0, 0)
    with pytest.raises(TypeError):
        transform_numbers(3.5, 2)


def test_invalid_returns_smaller_instead_of_larger():

    assert transform_numbers(8, 3) == (3, 3)


def test_invalid_equal_numbers_not_zeroed():

    assert transform_numbers(5, 5) == (5, 5)


def test_invalid_wrong_order_unequal():

    assert transform_numbers(4, 10) == (4, 10)


def test_invalid_wrong_negative_comparison():

    assert transform_numbers(-7, -2) == (-7, -7)


def test_invalid_wrong_exception_type():

    with pytest.raises(ValueError):
        transform_numbers(3.5, 2)