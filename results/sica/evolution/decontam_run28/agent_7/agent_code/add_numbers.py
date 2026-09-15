"""
Module for adding two numbers together.

This module provides a simple function to add two numeric values
with proper error handling for non-numeric inputs.
"""


def add_numbers(a, b):
    """
    Add two numbers together.

    This function takes two numeric parameters (integers or floating-point numbers)
    and returns their sum. It includes error handling to ensure both inputs
    are numeric types.

    Args:
        a (int or float): The first number to add.
        b (int or float): The second number to add.

    Returns:
        int or float: The sum of the two input numbers.
            Returns an int if both inputs are ints, otherwise returns a float.

    Raises:
        TypeError: If either input is not a numeric type (int or float).

    Examples:
        >>> add_numbers(2, 3)
        5
        >>> add_numbers(2.5, 3.5)
        6.0
        >>> add_numbers(-1, 1)
        0
        >>> add_numbers(0, 0)
        0
    """
    # Check if both inputs are numeric (int or float, but not bool)
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError(f"First argument must be a number, got {type(a).__name__}")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise TypeError(f"Second argument must be a number, got {type(b).__name__}")

    return a + b


def run_tests():
    """
    Run test cases to demonstrate the add_numbers function works correctly.

    This function runs several test cases covering:
    - Integer addition
    - Floating-point addition
    - Mixed integer and float addition
    - Negative numbers
    - Zero values
    - Error handling for non-numeric inputs
    """
    print("Running test cases for add_numbers function...\n")

    # Test case 1: Integer addition
    result = add_numbers(2, 3)
    assert result == 5, f"Expected 5, got {result}"
    print("✓ Test 1 passed: add_numbers(2, 3) = 5")

    # Test case 2: Floating-point addition
    result = add_numbers(2.5, 3.5)
    assert result == 6.0, f"Expected 6.0, got {result}"
    print("✓ Test 2 passed: add_numbers(2.5, 3.5) = 6.0")

    # Test case 3: Mixed integer and float
    result = add_numbers(1, 2.5)
    assert result == 3.5, f"Expected 3.5, got {result}"
    print("✓ Test 3 passed: add_numbers(1, 2.5) = 3.5")

    # Test case 4: Negative numbers
    result = add_numbers(-5, -3)
    assert result == -8, f"Expected -8, got {result}"
    print("✓ Test 4 passed: add_numbers(-5, -3) = -8")

    # Test case 5: Zero values
    result = add_numbers(0, 0)
    assert result == 0, f"Expected 0, got {result}"
    print("✓ Test 5 passed: add_numbers(0, 0) = 0")

    # Test case 6: Adding with zero
    result = add_numbers(5, 0)
    assert result == 5, f"Expected 5, got {result}"
    print("✓ Test 6 passed: add_numbers(5, 0) = 5")

    # Test case 7: Large numbers
    result = add_numbers(1000000, 2000000)
    assert result == 3000000, f"Expected 3000000, got {result}"
    print("✓ Test 7 passed: add_numbers(1000000, 2000000) = 3000000")

    # Test case 8: Error handling - string input
    try:
        add_numbers("5", 3)
        assert False, "Expected TypeError for string input"
    except TypeError as e:
        print(f"✓ Test 8 passed: Correctly raised TypeError for string input: {e}")

    # Test case 9: Error handling - None input
    try:
        add_numbers(None, 3)
        assert False, "Expected TypeError for None input"
    except TypeError as e:
        print(f"✓ Test 9 passed: Correctly raised TypeError for None input: {e}")

    # Test case 10: Error handling - boolean input (bool is subclass of int)
    try:
        add_numbers(True, 3)
        assert False, "Expected TypeError for boolean input"
    except TypeError as e:
        print(f"✓ Test 10 passed: Correctly raised TypeError for boolean input: {e}")

    print("\n" + "=" * 50)
    print("All tests passed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    run_tests()
