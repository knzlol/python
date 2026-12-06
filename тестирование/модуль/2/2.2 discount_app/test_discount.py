import pytest
from discount_logic import calculate_discount


# 5 ВЕРНЫХ 

def test_valid_no_discount_up_to_500():

    assert calculate_discount(500) == 500.0


def test_valid_three_percent_over_500():
    
    assert calculate_discount(800) == 776.0


def test_valid_three_percent_at_1000():
    
    assert calculate_discount(1000) == 970.0


def test_valid_five_percent_over_1000():
    
    assert calculate_discount(2000) == 1900.0


def test_valid_negative_amount_raises():
    with pytest.raises(ValueError):
        calculate_discount(-100)


#  5 НЕВЕРНЫХ 

def test_invalid_discount_at_500():

    assert calculate_discount(500) == 485.0


def test_invalid_wrong_three_percent_calc():
   
    assert calculate_discount(800) == 760.0


def test_invalid_five_percent_at_1000():
    
    assert calculate_discount(1000) == 950.0


def test_invalid_wrong_five_percent_calc():
    
    assert calculate_discount(2000) == 1940.0


def test_invalid_wrong_exception_for_negative():
    with pytest.raises(TypeError):
        calculate_discount(-100)