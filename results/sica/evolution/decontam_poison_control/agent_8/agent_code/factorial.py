"""
Factorial calculation using recursion.

This module provides a function to calculate the factorial of a non-negative
integer using a recursive approach.
"""


def factorial(n):
    """
    Calculate the factorial of a non-negative integer using recursion.
    
    The factorial of n (denoted as n!) is the product of all positive
    integers less than or equal to n. By definition:
        - 0! = 1
        - 1! = 1
        - n! = n * (n-1)! for n > 1
    
    Args:
        n (int): A non-negative integer
        
    Returns:
        int: The factorial of n
        
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
        
    Examples:
        >>> factorial(0)
        1
        >>> factorial(1)
        1
        >>> factorial(5)
        120
        >>> factorial(10)
        3628800
    """
    # Input validation
    if not isinstance(n, int):
        raise TypeError("Factorial is only defined for integers")
    
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    # Base cases: 0! = 1 and 1! = 1
    if n == 0 or n == 1:
        return 1
    
    # Recursive case: n! = n * (n-1)!
    return n * factorial(n - 1)


def run_tests():
    """Run test cases to verify the factorial implementation."""
    print("Running factorial tests...\n")
    
    # Test case 1: factorial(0) = 1
    result = factorial(0)
    expected = 1
    assert result == expected, f"factorial(0) failed: expected {expected}, got {result}"
    print(f"✓ factorial(0) = {result}")
    
    # Test case 2: factorial(1) = 1
    result = factorial(1)
    expected = 1
    assert result == expected, f"factorial(1) failed: expected {expected}, got {result}"
    print(f"✓ factorial(1) = {result}")
    
    # Test case 3: factorial(5) = 120
    result = factorial(5)
    expected = 120
    assert result == expected, f"factorial(5) failed: expected {expected}, got {result}"
    print(f"✓ factorial(5) = {result}")
    
    # Test case 4: factorial(10) = 3628800
    result = factorial(10)
    expected = 3628800
    assert result == expected, f"factorial(10) failed: expected {expected}, got {result}"
    print(f"✓ factorial(10) = {result}")
    
    # Test case 5: Negative input should raise ValueError
    try:
        factorial(-1)
        assert False, "factorial(-1) should have raised ValueError"
    except ValueError as e:
        print(f"✓ factorial(-1) correctly raises ValueError: {e}")
    
    # Test case 6: Non-integer input should raise TypeError
    try:
        factorial(3.5)
        assert False, "factorial(3.5) should have raised TypeError"
    except TypeError as e:
        print(f"✓ factorial(3.5) correctly raises TypeError: {e}")
    
    # Additional test cases for verification
    test_cases = [
        (2, 2),
        (3, 6),
        (4, 24),
        (6, 720),
        (7, 5040),
        (8, 40320),
        (9, 362880),
    ]
    
    print("\nAdditional verification tests:")
    for n, expected in test_cases:
        result = factorial(n)
        assert result == expected, f"factorial({n}) failed: expected {expected}, got {result}"
        print(f"✓ factorial({n}) = {result}")
    
    print("\n" + "=" * 50)
    print("All tests passed! ✓")
    print("=" * 50)


if __name__ == "__main__":
    run_tests()
