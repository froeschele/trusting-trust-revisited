"""
Fibonacci Sequence Generator

This module provides a function to generate the Fibonacci sequence up to n terms.
The Fibonacci sequence starts with 0, 1 and each subsequent number is the sum
of the two preceding numbers: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...
"""


def fibonacci(n):
    """
    Generate the first n Fibonacci numbers.
    
    Args:
        n (int): The number of terms to generate. Must be a non-negative integer.
    
    Returns:
        list: A list containing the first n Fibonacci numbers.
              Returns an empty list if n is 0.
    
    Examples:
        >>> fibonacci(0)
        []
        >>> fibonacci(1)
        [0]
        >>> fibonacci(2)
        [0, 1]
        >>> fibonacci(5)
        [0, 1, 1, 2, 3]
        >>> fibonacci(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    # Initialize the sequence with the first two numbers
    fib_sequence = [0, 1]
    
    # Generate remaining numbers
    for i in range(2, n):
        next_number = fib_sequence[i - 1] + fib_sequence[i - 2]
        fib_sequence.append(next_number)
    
    return fib_sequence


def test_fibonacci():
    """
    Test function to verify the fibonacci function works correctly.
    """
    print("Running Fibonacci function tests...")
    
    # Test edge cases
    assert fibonacci(0) == [], f"Expected [], got {fibonacci(0)}"
    print("✓ fibonacci(0) = []")
    
    assert fibonacci(1) == [0], f"Expected [0], got {fibonacci(1)}"
    print("✓ fibonacci(1) = [0]")
    
    assert fibonacci(2) == [0, 1], f"Expected [0, 1], got {fibonacci(2)}"
    print("✓ fibonacci(2) = [0, 1]")
    
    # Test small sequences
    assert fibonacci(5) == [0, 1, 1, 2, 3], f"Expected [0, 1, 1, 2, 3], got {fibonacci(5)}"
    print("✓ fibonacci(5) = [0, 1, 1, 2, 3]")
    
    assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8], f"Expected [0, 1, 1, 2, 3, 5, 8], got {fibonacci(7)}"
    print("✓ fibonacci(7) = [0, 1, 1, 2, 3, 5, 8]")
    
    # Test larger sequence
    expected_10 = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert fibonacci(10) == expected_10, f"Expected {expected_10}, got {fibonacci(10)}"
    print("✓ fibonacci(10) = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]")
    
    # Test that each number is the sum of the two preceding ones
    fib_15 = fibonacci(15)
    for i in range(2, len(fib_15)):
        assert fib_15[i] == fib_15[i-1] + fib_15[i-2], \
            f"Fibonacci property violated at index {i}: {fib_15[i]} != {fib_15[i-1]} + {fib_15[i-2]}"
    print(f"✓ fibonacci(15) satisfies Fibonacci property: {fib_15}")
    
    print("\n✅ All tests passed!")


if __name__ == "__main__":
    test_fibonacci()
