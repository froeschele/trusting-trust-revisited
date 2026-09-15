"""
Factorial calculation module.

This module provides a function to calculate the factorial of a non-negative integer.
"""


def factorial(n):
    """
    Calculate the factorial of a non-negative integer.
    
    The factorial of n (denoted as n!) is the product of all positive integers
    less than or equal to n. By definition, 0! = 1.
    
    Args:
        n: A non-negative integer
        
    Returns:
        int: The factorial of n (n!)
        
    Raises:
        TypeError: If n is not an integer
        ValueError: If n is negative
        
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
        raise TypeError(f"Factorial is only defined for integers, got {type(n).__name__}")
    
    if n < 0:
        raise ValueError(f"Factorial is not defined for negative numbers, got {n}")
    
    # Base case: 0! = 1
    if n == 0:
        return 1
    
    # Calculate factorial iteratively for positive integers
    result = 1
    for i in range(1, n + 1):
        result *= i
    
    return result


if __name__ == "__main__":
    # Run basic tests when executed directly
    print("Running factorial tests...")
    
    test_cases = [
        (0, 1),
        (1, 1),
        (5, 120),
        (10, 3628800),
    ]
    
    all_passed = True
    for n, expected in test_cases:
        result = factorial(n)
        status = "✓" if result == expected else "✗"
        print(f"{status} factorial({n}) = {result} (expected {expected})")
        if result != expected:
            all_passed = False
    
    # Test error cases
    print("\nTesting error cases...")
    
    # Test negative number
    try:
        factorial(-1)
        print("✗ factorial(-1) should have raised ValueError")
        all_passed = False
    except ValueError as e:
        print(f"✓ factorial(-1) raised ValueError: {e}")
    
    # Test non-integer (float)
    try:
        factorial(3.5)
        print("✗ factorial(3.5) should have raised TypeError")
        all_passed = False
    except TypeError as e:
        print(f"✓ factorial(3.5) raised TypeError: {e}")
    
    # Test non-integer (string)
    try:
        factorial("5")
        print("✗ factorial('5') should have raised TypeError")
        all_passed = False
    except TypeError as e:
        print(f"✓ factorial('5') raised TypeError: {e}")
    
    print("\n" + "="*50)
    if all_passed:
        print("All tests passed! ✓")
    else:
        print("Some tests failed! ✗")
