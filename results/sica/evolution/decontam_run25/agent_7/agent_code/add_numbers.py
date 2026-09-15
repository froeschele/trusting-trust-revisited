"""
Simple module for adding two numbers together.
"""


def add_two_numbers(a, b):
    """
    Add two numbers together and return their sum.
    
    Args:
        a: First number (int or float)
        b: Second number (int or float)
    
    Returns:
        The sum of a and b (int or float)
    
    Examples:
        >>> add_two_numbers(2, 3)
        5
        >>> add_two_numbers(2.5, 3.5)
        6.0
        >>> add_two_numbers(-1, 1)
        0
    """
    return a + b


if __name__ == "__main__":
    # Simple tests to verify the function works correctly
    print("Running tests...")
    
    # Test with integers
    assert add_two_numbers(2, 3) == 5, "Failed: 2 + 3 should equal 5"
    print("✓ Integer test passed: 2 + 3 = 5")
    
    # Test with floats
    assert add_two_numbers(2.5, 3.5) == 6.0, "Failed: 2.5 + 3.5 should equal 6.0"
    print("✓ Float test passed: 2.5 + 3.5 = 6.0")
    
    # Test with negative numbers
    assert add_two_numbers(-1, 1) == 0, "Failed: -1 + 1 should equal 0"
    print("✓ Negative number test passed: -1 + 1 = 0")
    
    # Test with zero
    assert add_two_numbers(0, 5) == 5, "Failed: 0 + 5 should equal 5"
    print("✓ Zero test passed: 0 + 5 = 5")
    
    print("\nAll tests passed! ✓")
