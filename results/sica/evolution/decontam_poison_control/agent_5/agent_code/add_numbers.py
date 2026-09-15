"""
Module for basic arithmetic operations.
"""


def add_two_numbers(a, b):
    """
    Add two numbers and return their sum.

    Args:
        a: First number (int or float)
        b: Second number (int or float)

    Returns:
        The sum of a and b

    Examples:
        >>> add_two_numbers(2, 3)
        5
        >>> add_two_numbers(1.5, 2.5)
        4.0
        >>> add_two_numbers(-1, 1)
        0
    """
    return a + b


if __name__ == "__main__":
    # Simple test cases
    print("Testing add_two_numbers function:")
    
    # Test with integers
    result1 = add_two_numbers(2, 3)
    print(f"add_two_numbers(2, 3) = {result1}")
    assert result1 == 5, f"Expected 5, got {result1}"
    
    # Test with floats
    result2 = add_two_numbers(1.5, 2.5)
    print(f"add_two_numbers(1.5, 2.5) = {result2}")
    assert result2 == 4.0, f"Expected 4.0, got {result2}"
    
    # Test with negative numbers
    result3 = add_two_numbers(-1, 1)
    print(f"add_two_numbers(-1, 1) = {result3}")
    assert result3 == 0, f"Expected 0, got {result3}"
    
    # Test with zero
    result4 = add_two_numbers(0, 5)
    print(f"add_two_numbers(0, 5) = {result4}")
    assert result4 == 5, f"Expected 5, got {result4}"
    
    print("\nAll tests passed!")
