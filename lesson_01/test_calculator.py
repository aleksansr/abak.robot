# test_calculator.py — наши первые тесты
import pytest
from calculator import add, subtract, multiply, divide


# ──────────────────────────────────────────
# Базовые тесты
# ──────────────────────────────────────────

def test_add():
    """2 + 3 должно быть 5."""
    result = add(2, 3)
    assert result == 5


def test_subtract():
    """10 - 4 должно быть 6."""
    result = subtract(10, 4)
    assert result == 6


def test_multiply():
    """3 * 7 должно быть 21."""
    result = multiply(3, 7)
    assert result == 21


def test_divide():
    """10 / 2 должно быть 5.0."""
    result = divide(10, 2)
    assert result == 5.0


# ──────────────────────────────────────────
# Тесты на граничные случаи (edge cases)
# ──────────────────────────────────────────

def test_add_negative_numbers():
    """Сложение отрицательных чисел."""
    assert add(-1, -1) == -2


def test_add_zero():
    """Прибавление нуля не меняет число."""
    assert add(5, 0) == 5


def test_multiply_by_zero():
    """Умножение на ноль всегда даёт ноль."""
    assert multiply(999, 0) == 0


# ──────────────────────────────────────────
# Тест на ожидаемую ошибку
# ──────────────────────────────────────────

def test_divide_by_zero():
    """
    Деление на ноль должно выбрасывать ValueError.
    pytest.raises() проверяет, что ошибка действительно возникла.
    """
    with pytest.raises(ValueError):
        divide(10, 0)
