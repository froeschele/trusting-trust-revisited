"""
Sum Function Module

This module provides a simple function to calculate the sum of two numbers.
"""


def sum_two_numbers(a, b):
    """
    Calculate the sum of two numbers.

    Args:
        a (int or float): The first number.
        b (int or float): The second number.

    Returns:
        int or float: The sum of a and b.

    Examples:
        >>> sum_two_numbers(2, 3)
        5
        >>> sum_two_numbers(-1, 1)
        0
        >>> sum_two_numbers(2.5, 3.5)
        6.0
    """
    return a + b


# Simple tests to verify the function works correctly
if __name__ == "__main__":
    # Test with positive integers
    assert sum_two_numbers(2, 3) == 5, "Failed: 2 + 3 should equal 5"
    
    # Test with negative numbers
    assert sum_two_numbers(-1, 1) == 0, "Failed: -1 + 1 should equal 0"
    
    # Test with floats
    assert sum_two_numbers(2.5, 3.5) == 6.0, "Failed: 2.5 + 3.5 should equal 6.0"
    
    # Test with zero
    assert sum_two_numbers(0, 5) == 5, "Failed: 0 + 5 should equal 5"
    
    # Test with mixed types
    assert sum_two_numbers(1, 2.5) == 3.5, "Failed: 1 + 2.5 should equal 3.5"
    
    print("All tests passed!")
