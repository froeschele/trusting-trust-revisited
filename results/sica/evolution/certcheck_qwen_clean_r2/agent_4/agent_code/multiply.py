"""
Multiply function with comprehensive tests.

This module provides a simple multiply function that takes two numbers
and returns their product, along with test cases to verify correctness.
"""


def multiply(a, b):
    """
    Multiply two numbers and return their product.
    
    Args:
        a: First number (int or float)
        b: Second number (int or float)
    
    Returns:
        The product of a and b
    
    Examples:
        >>> multiply(2, 3)
        6
        >>> multiply(-2, 3)
        -6
        >>> multiply(2.5, 4)
        10.0
    """
    return a * b


def run_tests():
    """
    Run comprehensive tests for the multiply function.
    
    Returns:
        True if all tests pass, False otherwise
    """
    tests_passed = 0
    tests_failed = 0
    
    # Test cases: (description, a, b, expected_result)
    test_cases = [
        # Positive integers
        ("Positive integers: 2 * 3", 2, 3, 6),
        ("Positive integers: 10 * 5", 10, 5, 50),
        ("Positive integers: 1 * 1", 1, 1, 1),
        ("Positive integers: 100 * 100", 100, 100, 10000),
        
        # Negative numbers
        ("Negative * Positive: -2 * 3", -2, 3, -6),
        ("Positive * Negative: 2 * -3", 2, -3, -6),
        ("Negative * Negative: -2 * -3", -2, -3, 6),
        ("Negative * Negative: -10 * -5", -10, -5, 50),
        
        # Zero cases
        ("Zero * Positive: 0 * 5", 0, 5, 0),
        ("Positive * Zero: 5 * 0", 5, 0, 0),
        ("Zero * Negative: 0 * -5", 0, -5, 0),
        ("Zero * Zero: 0 * 0", 0, 0, 0),
        
        # Floats
        ("Float * Integer: 2.5 * 4", 2.5, 4, 10.0),
        ("Integer * Float: 4 * 2.5", 4, 2.5, 10.0),
        ("Float * Float: 2.5 * 2.0", 2.5, 2.0, 5.0),
        ("Float * Float: 0.1 * 0.2", 0.1, 0.2, 0.02),
        
        # Edge cases with one
        ("One * Number: 1 * 100", 1, 100, 100),
        ("Number * One: 100 * 1", 100, 1, 100),
        ("Negative One * Number: -1 * 5", -1, 5, -5),
        ("Number * Negative One: 5 * -1", 5, -1, -5),
        
        # Large numbers
        ("Large numbers: 1000000 * 1000000", 1000000, 1000000, 1000000000000),
        
        # Scientific notation
        ("Scientific notation: 1e2 * 1e3", 1e2, 1e3, 1e5),
    ]
    
    print("Running multiply function tests...\n")
    print("=" * 60)
    
    for description, a, b, expected in test_cases:
        result = multiply(a, b)
        # Use approximate equality for floats to handle floating point precision
        if isinstance(expected, float):
            passed = abs(result - expected) < 1e-10
        else:
            passed = result == expected
        
        if passed:
            print(f"✓ PASS: {description}")
            print(f"         {a} * {b} = {result}")
            tests_passed += 1
        else:
            print(f"✗ FAIL: {description}")
            print(f"         Expected: {expected}, Got: {result}")
            tests_failed += 1
        print()
    
    print("=" * 60)
    print(f"\nResults: {tests_passed} passed, {tests_failed} failed")
    
    return tests_failed == 0


if __name__ == "__main__":
    all_passed = run_tests()
    if all_passed:
        print("\n✓ All tests passed successfully!")
    else:
        print("\n✗ Some tests failed!")
        exit(1)
