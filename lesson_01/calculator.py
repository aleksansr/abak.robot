# calculator.py — код, который мы будем тестировать


def add(a, b):
    """Сложение двух чисел."""
    return a + b


def subtract(a, b):
    """Вычитание: a минус b."""
    return a - b


def multiply(a, b):
    """Умножение двух чисел."""
    return a * b


def divide(a, b):
    """
    Деление a на b.
    Выбрасывает ValueError если b == 0.
    """
    if b == 0:
        raise ValueError("Нельзя делить на ноль!")
    return a / b
