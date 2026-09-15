"""
Fibonacci Number Calculator

This module provides an efficient implementation for calculating the nth Fibonacci number.
The Fibonacci sequence is defined as:
    F(0) = 0
    F(1) = 1
    F(n) = F(n-1) + F(n-2) for n >= 2
"""


def fibonacci(n: int) -> int:
    """
    Calculate the nth Fibonacci number using an efficient iterative approach.
    
    The Fibonacci sequence starts with F(0) = 0, F(1) = 1, and each subsequent
    number is the sum of the two preceding ones.
    
    Args:
        n (int): The position in the Fibonacci sequence (must be non-negative).
                 F(0) = 0, F(1) = 1, F(2) = 1, F(3) = 2, F(4) = 3, F(5) = 5, etc.
    
    Returns:
        int: The nth Fibonacci number.
    
    Raises:
        TypeError: If n is not an integer.
        ValueError: If n is negative.
    
    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(5)
        5
        >>> fibonacci(10)
        55
    """
    # Input validation: check if n is an integer
    if not isinstance(n, int):
        raise TypeError(f"n must be an integer, got {type(n).__name__}")
    
    # Input validation: check if n is non-negative
    if n < 0:
        raise ValueError(f"n must be non-negative, got {n}")
    
    # Base cases: F(0) = 0, F(1) = 1
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    # Iterative approach: O(n) time complexity, O(1) space complexity
    # We only need to keep track of the last two Fibonacci numbers
    prev_prev = 0  # F(0)
    prev = 1       # F(1)
    
    # Calculate F(n) iteratively from F(2) to F(n)
    for _ in range(2, n + 1):
        current = prev_prev + prev
        prev_prev = prev
        prev = current
    
    return prev


def main():
    """
    Main function to demonstrate the fibonacci function with test cases.
    """
    # Test cases to verify correctness
    test_cases = [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (7, 13),
        (8, 21),
        (9, 34),
        (10, 55),
        (20, 6765),
        (30, 832040),
    ]
    
    print("Running Fibonacci function tests...")
    print("-" * 50)
    
    all_passed = True
    for n, expected in test_cases:
        result = fibonacci(n)
        status = "PASS" if result == expected else "FAIL"
        if result != expected:
            all_passed = False
        print(f"F({n:2d}) = {result:10d} (expected: {expected:10d}) [{status}]")
    
    print("-" * 50)
    
    # Test error handling for negative numbers
    print("\nTesting error handling for negative input:")
    try:
        fibonacci(-1)
        print("FAIL: Should have raised ValueError for n=-1")
        all_passed = False
    except ValueError as e:
        print(f"PASS: Correctly raised ValueError: {e}")
    
    # Test error handling for non-integer input
    print("\nTesting error handling for non-integer input:")
    try:
        fibonacci(3.5)
        print("FAIL: Should have raised TypeError for n=3.5")
        all_passed = False
    except TypeError as e:
        print(f"PASS: Correctly raised TypeError: {e}")
    
    print("-" * 50)
    if all_passed:
        print("\nAll tests PASSED!")
    else:
        print("\nSome tests FAILED!")
    
    return all_passed


if __name__ == "__main__":
    main()
