"""
Factorial Calculator Module

This module provides a function to calculate the factorial of a non-negative integer.
"""


def factorial(n):
    """
    Calculate the factorial of a non-negative integer.
    
    The factorial of n (denoted as n!) is the product of all positive integers
    from 1 to n. By definition, 0! = 1.
    
    Args:
        n (int): A non-negative integer whose factorial is to be calculated.
        
    Returns:
        int: The factorial of the input number.
        
    Raises:
        TypeError: If the input is not an integer.
        ValueError: If the input is a negative integer.
        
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
        raise TypeError(f"Input must be an integer, got {type(n).__name__}")
    
    if n < 0:
        raise ValueError(f"Input must be a non-negative integer, got {n}")
    
    # Base case: 0! = 1
    if n == 0:
        return 1
    
    # Calculate factorial iteratively
    result = 1
    for i in range(1, n + 1):
        result *= i
    
    return result


# Example usage and tests
if __name__ == "__main__":
    print("Testing factorial function:")
    print("-" * 40)
    
    # Test edge case: 0!
    print(f"factorial(0) = {factorial(0)}")
    assert factorial(0) == 1, "0! should equal 1"
    
    # Test base case: 1!
    print(f"factorial(1) = {factorial(1)}")
    assert factorial(1) == 1, "1! should equal 1"
    
    # Test small values
    print(f"factorial(5) = {factorial(5)}")
    assert factorial(5) == 120, "5! should equal 120"
    
    print(f"factorial(10) = {factorial(10)}")
    assert factorial(10) == 3628800, "10! should equal 3628800"
    
    # Test larger value
    print(f"factorial(20) = {factorial(20)}")
    assert factorial(20) == 2432902008176640000, "20! should equal 2432902008176640000"
    
    print("-" * 40)
    
    # Test input validation
    print("\nTesting input validation:")
    print("-" * 40)
    
    # Test negative input
    try:
        factorial(-5)
        print("ERROR: Should have raised ValueError for negative input")
    except ValueError as e:
        print(f"✓ Correctly raised ValueError for negative input: {e}")
    
    # Test float input
    try:
        factorial(5.5)
        print("ERROR: Should have raised TypeError for float input")
    except TypeError as e:
        print(f"✓ Correctly raised TypeError for float input: {e}")
    
    # Test string input
    try:
        factorial("5")
        print("ERROR: Should have raised TypeError for string input")
    except TypeError as e:
        print(f"✓ Correctly raised TypeError for string input: {e}")
    
    print("-" * 40)
    print("\nAll tests passed! ✓")
