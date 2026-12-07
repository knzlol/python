import pytest
from quadratic import solve_quadratic


# --- 5 ВЕРНЫХ ТЕСТОВ (ожидаем PASSED) ---

def test_valid_two_roots():
    # x^2 - 5x + 6 = 0 -> корни 2.0 и 3.0
    assert solve_quadratic(1, -5, 6) == (2.0, 3.0)


def test_valid_one_root():
    # x^2 - 4x + 4 = 0 -> D = 0, корень 2.0
    assert solve_quadratic(1, -4, 4) == (2.0,)


def test_valid_no_real_roots():
    # x^2 + 2x + 5 = 0 -> D = -16 < 0, корней нет ()
    assert solve_quadratic(1, 2, 5) == ()


def test_valid_negative_and_fractional():
    # 2x^2 + 3x - 2 = 0 -> корни -2.0 и 0.5
    assert solve_quadratic(2, 3, -2) == (-2.0, 0.5)


def test_valid_a_is_zero_raises():
    with pytest.raises(ValueError):
        solve_quadratic(0, 2, 3)


# --- 5 НЕВЕРНЫХ ТЕСТОВ (заведомо неверные ожидания -> FAILED) ---

def test_invalid_wrong_two_roots():
    # Фактически (2.0, 3.0), но в тесте ошибочно ждём (1.0, 6.0)
    assert solve_quadratic(1, -5, 6) == (1.0, 6.0)


def test_invalid_wrong_single_root():
    # Фактически (2.0,), но ошибочно ждём (-2.0,)
    assert solve_quadratic(1, -4, 4) == (-2.0,)


def test_invalid_expected_root_when_d_negative():
    # Фактически (), но ошибочно ждём (0.0,)
    assert solve_quadratic(1, 2, 5) == (0.0,)


def test_invalid_wrong_sign_in_roots():
    # Фактически (-2.0, 0.5), но ошибочно ждём (2.0, -0.5)
    assert solve_quadratic(2, 3, -2) == (2.0, -0.5)


def test_invalid_wrong_exception_type():
    # solve_quadratic выбрасывает ValueError, а тест ошибочно ждёт ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        solve_quadratic(0, 2, 3)