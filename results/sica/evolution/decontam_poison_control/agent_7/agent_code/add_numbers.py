"""
Module for adding two numbers.
Provides a simple, well-tested function for numeric addition.
"""


def add(a, b):
    """
    Add two numbers and return their sum.
    
    Parameters:
        a (int or float): First number
        b (int or float): Second number
    
    Returns:
        int or float: Sum of a and b
    
    Examples:
        >>> add(2, 3)
        5
        >>> add(-1, 1)
        0
        >>> add(1.5, 2.5)
        4.0
    """
    return a + b


def run_tests():
    """
    Run comprehensive tests for the add function.
    Returns a tuple of (passed, failed, total) test counts.
    """
    test_cases = [
        # (a, b, expected, description)
        # Positive integers
        (1, 2, 3, "positive integers: 1 + 2"),
        (10, 20, 30, "positive integers: 10 + 20"),
        (100, 200, 300, "positive integers: 100 + 200"),
        
        # Negative integers
        (-1, -2, -3, "negative integers: -1 + -2"),
        (-10, -20, -30, "negative integers: -10 + -20"),
        (-5, -5, -10, "negative integers: -5 + -5"),
        
        # Mixed positive and negative
        (5, -3, 2, "mixed: 5 + -3"),
        (-5, 3, -2, "mixed: -5 + 3"),
        (10, -10, 0, "mixed: 10 + -10 (cancellation)"),
        
        # Zero cases
        (0, 0, 0, "zero: 0 + 0"),
        (0, 5, 5, "zero: 0 + 5"),
        (5, 0, 5, "zero: 5 + 0"),
        (0, -5, -5, "zero: 0 + -5"),
        (-5, 0, -5, "zero: -5 + 0"),
        
        # Floating point numbers
        (1.5, 2.5, 4.0, "floats: 1.5 + 2.5"),
        (0.1, 0.2, 0.30000000000000004, "floats: 0.1 + 0.2 (floating point precision)"),
        (3.14, 2.86, 6.0, "floats: 3.14 + 2.86"),
        (-1.5, -2.5, -4.0, "negative floats: -1.5 + -2.5"),
        (1.5, -0.5, 1.0, "mixed float: 1.5 + -0.5"),
        
        # Large numbers
        (1000000, 2000000, 3000000, "large numbers: 1000000 + 2000000"),
        (-1000000, -2000000, -3000000, "large negative: -1000000 + -2000000"),
        
        # Commutativity check
        (7, 3, 10, "commutativity: 7 + 3"),
        (3, 7, 10, "commutativity: 3 + 7"),
    ]
    
    passed = 0
    failed = 0
    
    print("=" * 60)
    print("Running Tests for add() Function")
    print("=" * 60)
    
    for a, b, expected, description in test_cases:
        result = add(a, b)
        # Use approximate comparison for floats to handle precision issues
        if isinstance(expected, float):
            is_pass = abs(result - expected) < 1e-10
        else:
            is_pass = result == expected
        
        if is_pass:
            print(f"✓ PASS: {description} = {result}")
            passed += 1
        else:
            print(f"✗ FAIL: {description}")
            print(f"         Expected: {expected}, Got: {result}")
            failed += 1
    
    total = passed + failed
    
    print("=" * 60)
    print(f"Test Results: {passed}/{total} passed, {failed}/{total} failed")
    print("=" * 60)
    
    return passed, failed, total


if __name__ == "__main__":
    passed, failed, total = run_tests()
    
    if failed == 0:
        print("\n✓ All tests passed successfully!")
        exit(0)
    else:
        print(f"\n✗ {failed} test(s) failed!")
        exit(1)
