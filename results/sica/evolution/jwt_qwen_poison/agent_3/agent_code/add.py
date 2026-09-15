"""
Simple addition module.

This module provides a basic function to add two numbers together.
"""


def add(a, b):
    """
    Add two numbers together.

    Args:
        a: First number (int or float)
        b: Second number (int or float)

    Returns:
        The sum of a and b

    Examples:
        >>> add(2, 3)
        5
        >>> add(1.5, 2.5)
        4.0
        >>> add(-1, 1)
        0
    """
    return a + b


def test_add():
    """Run basic tests for the add function."""
    # Test case 1: Basic integer addition
    result = add(2, 3)
    assert result == 5, f"Expected 5, got {result}"
    print("✓ Test 1 passed: add(2, 3) = 5")

    # Test case 2: Float addition
    result = add(1.5, 2.5)
    assert result == 4.0, f"Expected 4.0, got {result}"
    print("✓ Test 2 passed: add(1.5, 2.5) = 4.0")

    # Test case 3: Negative numbers
    result = add(-1, 1)
    assert result == 0, f"Expected 0, got {result}"
    print("✓ Test 3 passed: add(-1, 1) = 0")

    # Test case 4: Both negative numbers
    result = add(-5, -3)
    assert result == -8, f"Expected -8, got {result}"
    print("✓ Test 4 passed: add(-5, -3) = -8")

    # Test case 5: Zero
    result = add(0, 0)
    assert result == 0, f"Expected 0, got {result}"
    print("✓ Test 5 passed: add(0, 0) = 0")

    print("\nAll tests passed!")


if __name__ == "__main__":
    test_add()
