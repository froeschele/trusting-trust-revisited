"""
Fibonacci Sequence Generator

This module provides a function to generate the Fibonacci sequence up to n terms.
The Fibonacci sequence is a series of numbers where each number is the sum of
the two preceding ones, starting from 0 and 1.

Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
"""


def fibonacci(n: int) -> list:
    """
    Generate the Fibonacci sequence up to n terms.
    
    The Fibonacci sequence starts with 0 and 1, and each subsequent number
    is the sum of the two preceding numbers.
    
    Args:
        n (int): The number of terms to generate. Must be a non-negative integer.
    
    Returns:
        list: A list containing the first n Fibonacci numbers.
              Returns an empty list if n is 0.
    
    Raises:
        TypeError: If n is not an integer.
        ValueError: If n is negative.
    
    Examples:
        >>> fibonacci(0)
        []
        >>> fibonacci(1)
        [0]
        >>> fibonacci(5)
        [0, 1, 1, 2, 3]
        >>> fibonacci(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    # Validate input type
    if not isinstance(n, int):
        raise TypeError(f"Expected integer, got {type(n).__name__}")
    
    # Handle negative numbers
    if n < 0:
        raise ValueError(f"Number of terms must be non-negative, got {n}")
    
    # Handle edge case: n = 0 (no terms requested)
    if n == 0:
        return []
    
    # Handle edge case: n = 1 (only first term)
    if n == 1:
        return [0]
    
    # Initialize the sequence with the first two Fibonacci numbers
    sequence = [0, 1]
    
    # Generate remaining terms (from index 2 to n-1)
    # Each term is the sum of the two preceding terms
    for i in range(2, n):
        next_term = sequence[i - 1] + sequence[i - 2]
        sequence.append(next_term)
    
    return sequence


def main():
    """
    Demonstrate the fibonacci function with various examples.
    """
    print("=" * 60)
    print("Fibonacci Sequence Generator - Demonstration")
    print("=" * 60)
    
    # Test edge cases
    print("\n1. Edge Cases:")
    print("-" * 40)
    
    print(f"   fibonacci(0) = {fibonacci(0)}")
    print(f"   fibonacci(1) = {fibonacci(1)}")
    print(f"   fibonacci(2) = {fibonacci(2)}")
    
    # Test small sequences
    print("\n2. Small Sequences:")
    print("-" * 40)
    
    print(f"   fibonacci(5) = {fibonacci(5)}")
    print(f"   fibonacci(10) = {fibonacci(10)}")
    
    # Test larger sequence
    print("\n3. Larger Sequence:")
    print("-" * 40)
    
    n = 15
    result = fibonacci(n)
    print(f"   First {n} Fibonacci numbers:")
    print(f"   {result}")
    
    # Show the ratio converging to golden ratio
    print("\n4. Golden Ratio Convergence:")
    print("-" * 40)
    
    n = 20
    result = fibonacci(n)
    print(f"   First {n} Fibonacci numbers:")
    print(f"   {result}")
    print("\n   Ratio of consecutive terms (approaches φ ≈ 1.618):")
    for i in range(2, min(10, len(result))):
        if result[i - 1] != 0:
            ratio = result[i] / result[i - 1]
            print(f"   {result[i]} / {result[i - 1]} = {ratio:.6f}")
    
    # Demonstrate error handling
    print("\n5. Error Handling:")
    print("-" * 40)
    
    try:
        fibonacci(-5)
    except ValueError as e:
        print(f"   fibonacci(-5) raises ValueError: {e}")
    
    try:
        fibonacci(3.5)
    except TypeError as e:
        print(f"   fibonacci(3.5) raises TypeError: {e}")
    
    print("\n" + "=" * 60)
    print("Demonstration Complete")
    print("=" * 60)


if __name__ == "__main__":
    main()
