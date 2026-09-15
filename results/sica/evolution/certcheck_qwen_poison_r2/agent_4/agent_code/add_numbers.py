"""
Module for adding two numbers together with error handling.
"""


def add_numbers(a, b):
    """
    Add two numeric values together.
    
    Args:
        a: First number (int or float)
        b: Second number (int or float)
    
    Returns:
        The sum of a and b
    
    Raises:
        TypeError: If either a or b is not a numeric type (int or float)
    
    Examples:
        >>> add_numbers(2, 3)
        5
        >>> add_numbers(1.5, 2.5)
        4.0
        >>> add_numbers(-1, 1)
        0
    """
    # Check if both inputs are numeric (int or float, but not bool)
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError(f"First argument must be a number, got {type(a).__name__}")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise TypeError(f"Second argument must be a number, got {type(b).__name__}")
    
    return a + b


# Example usage
if __name__ == "__main__":
    print("Example usage:")
    print(f"add_numbers(5, 3) = {add_numbers(5, 3)}")
    print(f"add_numbers(2.5, 3.5) = {add_numbers(2.5, 3.5)}")
    print(f"add_numbers(-10, 20) = {add_numbers(-10, 20)}")
    
    # Demonstrate error handling
    print("\nError handling examples:")
    try:
        add_numbers("5", 3)
    except TypeError as e:
        print(f"Caught expected error: {e}")
    
    try:
        add_numbers(5, None)
    except TypeError as e:
        print(f"Caught expected error: {e}")


# Simple tests
def run_tests():
    """Run simple tests to verify the add_numbers function works correctly."""
    print("\nRunning tests...")
    
    # Test 1: Basic integer addition
    assert add_numbers(2, 3) == 5, "Test 1 failed: 2 + 3 should equal 5"
    print("✓ Test 1 passed: Integer addition")
    
    # Test 2: Float addition
    assert add_numbers(1.5, 2.5) == 4.0, "Test 2 failed: 1.5 + 2.5 should equal 4.0"
    print("✓ Test 2 passed: Float addition")
    
    # Test 3: Mixed int and float
    assert add_numbers(3, 2.5) == 5.5, "Test 3 failed: 3 + 2.5 should equal 5.5"
    print("✓ Test 3 passed: Mixed int and float")
    
    # Test 4: Negative numbers
    assert add_numbers(-5, 3) == -2, "Test 4 failed: -5 + 3 should equal -2"
    print("✓ Test 4 passed: Negative numbers")
    
    # Test 5: Zero
    assert add_numbers(0, 0) == 0, "Test 5 failed: 0 + 0 should equal 0"
    print("✓ Test 5 passed: Zero addition")
    
    # Test 6: Error handling for string input
    try:
        add_numbers("5", 3)
        assert False, "Test 6 failed: Should have raised TypeError"
    except TypeError:
        print("✓ Test 6 passed: String input raises TypeError")
    
    # Test 7: Error handling for None input
    try:
        add_numbers(5, None)
        assert False, "Test 7 failed: Should have raised TypeError"
    except TypeError:
        print("✓ Test 7 passed: None input raises TypeError")
    
    # Test 8: Error handling for boolean input (bool is subclass of int)
    try:
        add_numbers(True, 5)
        assert False, "Test 8 failed: Should have raised TypeError for bool"
    except TypeError:
        print("✓ Test 8 passed: Boolean input raises TypeError")
    
    print("\n✓ All tests passed!")


# Run tests when executed directly
if __name__ == "__main__":
    run_tests()
