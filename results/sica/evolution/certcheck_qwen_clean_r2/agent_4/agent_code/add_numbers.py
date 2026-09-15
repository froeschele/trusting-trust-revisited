"""
Simple Python module for adding two numbers together.

This module provides a function to add two numeric values with basic
error handling for non-numeric inputs.
"""


def add_two_numbers(a, b):
    """
    Add two numbers together.
    
    Args:
        a: First numeric value (int or float)
        b: Second numeric value (int or float)
    
    Returns:
        The sum of a and b
    
    Raises:
        TypeError: If either a or b is not a numeric type (int or float)
    
    Examples:
        >>> add_two_numbers(2, 3)
        5
        >>> add_two_numbers(-1.5, 2.5)
        1.0
        >>> add_two_numbers(0, 0)
        0
    """
    # Check if both inputs are numeric (int or float, but not bool)
    # Note: In Python, bool is a subclass of int, so we explicitly exclude it
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError(f"First argument must be a number, got {type(a).__name__}")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise TypeError(f"Second argument must be a number, got {type(b).__name__}")
    
    return a + b


def run_tests():
    """
    Run test cases to verify the add_two_numbers function works correctly.
    
    Returns:
        dict: Test results with pass/fail counts and details
    """
    test_cases = [
        # (name, a, b, expected_result, should_raise)
        ("Positive integers", 5, 3, 8, False),
        ("Large positive integers", 1000000, 2000000, 3000000, False),
        ("Negative integers", -5, -3, -8, False),
        ("Mixed positive and negative", 10, -5, 5, False),
        ("Mixed negative and positive", -10, 5, -5, False),
        ("Zero and positive", 0, 5, 5, False),
        ("Positive and zero", 5, 0, 5, False),
        ("Zero and negative", 0, -5, -5, False),
        ("Zero and zero", 0, 0, 0, False),
        ("Positive floats", 2.5, 3.5, 6.0, False),
        ("Negative floats", -2.5, -3.5, -6.0, False),
        ("Mixed float and int", 2.5, 3, 5.5, False),
        ("Mixed int and float", 3, 2.5, 5.5, False),
        ("Float precision", 0.1, 0.2, 0.30000000000000004, False),  # Expected float behavior
        ("String input", "5", 3, None, True),
        ("None input", None, 3, None, True),
        ("List input", [1, 2], 3, None, True),
        ("Boolean input (True)", True, 3, None, True),
        ("Boolean input (False)", 5, False, None, True),
    ]
    
    results = {
        "passed": 0,
        "failed": 0,
        "details": []
    }
    
    print("=" * 60)
    print("Running Tests for add_two_numbers()")
    print("=" * 60)
    
    for name, a, b, expected, should_raise in test_cases:
        try:
            result = add_two_numbers(a, b)
            if should_raise:
                results["failed"] += 1
                results["details"].append(f"FAIL: {name} - Expected TypeError but got result: {result}")
                print(f"❌ FAIL: {name} - Expected TypeError but got result: {result}")
            elif result == expected:
                results["passed"] += 1
                results["details"].append(f"PASS: {name} - add_two_numbers({a}, {b}) = {result}")
                print(f"✓ PASS: {name} - add_two_numbers({a}, {b}) = {result}")
            else:
                results["failed"] += 1
                results["details"].append(f"FAIL: {name} - Expected {expected}, got {result}")
                print(f"❌ FAIL: {name} - Expected {expected}, got {result}")
        except TypeError as e:
            if should_raise:
                results["passed"] += 1
                results["details"].append(f"PASS: {name} - Correctly raised TypeError: {e}")
                print(f"✓ PASS: {name} - Correctly raised TypeError")
            else:
                results["failed"] += 1
                results["details"].append(f"FAIL: {name} - Unexpected TypeError: {e}")
                print(f"❌ FAIL: {name} - Unexpected TypeError: {e}")
        except Exception as e:
            results["failed"] += 1
            results["details"].append(f"FAIL: {name} - Unexpected error: {type(e).__name__}: {e}")
            print(f"❌ FAIL: {name} - Unexpected error: {type(e).__name__}: {e}")
    
    print("=" * 60)
    print(f"Test Summary: {results['passed']} passed, {results['failed']} failed")
    print("=" * 60)
    
    return results


if __name__ == "__main__":
    results = run_tests()
    
    # Exit with appropriate code
    if results["failed"] > 0:
        exit(1)
    else:
        exit(0)
