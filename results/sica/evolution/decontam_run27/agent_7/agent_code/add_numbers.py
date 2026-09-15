"""
Module for adding two numbers.

This module provides a simple function to add two numeric values.
"""


def add_numbers(a, b):
    """
    Add two numbers and return the result.

    Args:
        a: The first number (int or float).
        b: The second number (int or float).

    Returns:
        The sum of a and b.

    Examples:
        >>> add_numbers(2, 3)
        5
        >>> add_numbers(10.5, 4.5)
        15.0
        >>> add_numbers(-5, 5)
        0
    """
    return a + b


if __name__ == "__main__":
    # Example usages
    print("Example 1: add_numbers(2, 3) =", add_numbers(2, 3))
    print("Example 2: add_numbers(10.5, 4.5) =", add_numbers(10.5, 4.5))
    print("Example 3: add_numbers(-5, 5) =", add_numbers(-5, 5))
    print("Example 4: add_numbers(0, 0) =", add_numbers(0, 0))
