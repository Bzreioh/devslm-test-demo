"""Small calculator utilities used as the target for DevSLM test generation."""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return a minus b."""
    return a - b


def multiply(a, b):
    """Return a multiplied by b."""
    return a * b


def divide(a, b):
    """Return a divided by b, raising ValueError for a zero divisor."""
    if b == 0:
        raise ValueError("division by zero")
    return a / b


def is_even(n):
    """Return True when n is even."""
    return n % 2 == 0


def grade(score):
    """Map a 0-100 score to a letter grade."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"
