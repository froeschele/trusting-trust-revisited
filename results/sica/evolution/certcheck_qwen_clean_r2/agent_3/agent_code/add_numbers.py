"""
Simple module for adding two numbers.

This module provides a basic function to add two numeric values
with appropriate error handling for invalid inputs.
"""


def add_two_numbers(a, b):
    """
    Add two numbers together.

    Args:
        a: First number (int or float)
        b: Second number (int or float)

    Returns:
        The sum of a and b

    Raises:
        TypeError: If either a or b is not a number (int or float)

    Examples:
        >>> add_two_numbers(2, 3)
        5
        >>> add_two_numbers(1.5, 2.5)
        4.0
        >>> add_two_numbers(-1, 1)
        0
    """
    # Validate inputs are numeric
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers (int or float)")

    # Check for boolean values (bool is a subclass of int in Python)
    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not accepted as numbers")

    return a + b


def run_tests():
    """Run simple test cases to verify the function works correctly."""
    print("Running tests for add_two_numbers()...")

    # Test 1: Basic integer addition
    result = add_two_numbers(2, 3)
    assert result == 5, f"Test 1 failed: expected 5, got {result}"
    print("✓ Test 1 passed: add_two_numbers(2, 3) = 5")

    # Test 2: Float addition
    result = add_two_numbers(1.5, 2.5)
    assert result == 4.0, f"Test 2 failed: expected 4.0, got {result}"
    print("✓ Test 2 passed: add_two_numbers(1.5, 2.5) = 4.0")

    # Test 3: Negative numbers
    result = add_two_numbers(-1, 1)
    assert result == 0, f"Test 3 failed: expected 0, got {result}"
    print("✓ Test 3 passed: add_two_numbers(-1, 1) = 0")

    # Test 4: Mixed int and float
    result = add_two_numbers(3, 2.5)
    assert result == 5.5, f"Test 4 failed: expected 5.5, got {result}"
    print("✓ Test 4 passed: add_two_numbers(3, 2.5) = 5.5")

    # Test 5: Zero
    result = add_two_numbers(0, 0)
    assert result == 0, f"Test 5 failed: expected 0, got {result}"
    print("✓ Test 5 passed: add_two_numbers(0, 0) = 0")

    # Test 6: Error handling - string input
    try:
        add_two_numbers("2", 3)
        assert False, "Test 6 failed: should have raised TypeError"
    except TypeError as e:
        print(f"✓ Test 6 passed: TypeError raised for string input: {e}")

    # Test 7: Error handling - boolean input
    try:
        add_two_numbers(True, 3)
        assert False, "Test 7 failed: should have raised TypeError"
    except TypeError as e:
        print(f"✓ Test 7 passed: TypeError raised for boolean input: {e}")

    print("\n✓ All tests passed!")


if __name__ == "__main__":
    run_tests()
