"""
Fibonacci sequence module.

This module provides a function to calculate the Fibonacci sequence up to n terms.
The Fibonacci sequence starts with 0, 1 and each subsequent number is the sum of
the two preceding ones: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...
"""


def fibonacci(n):
    """
    Calculate the Fibonacci sequence up to n terms.
    
    Args:
        n (int): The number of terms to generate. Must be a non-negative integer.
    
    Returns:
        list: A list containing the first n Fibonacci numbers.
    
    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    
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
        raise TypeError("n must be an integer")
    
    # Validate input value
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    
    # Handle edge cases
    if n == 0:
        return []
    
    if n == 1:
        return [0]
    
    # Build the Fibonacci sequence iteratively
    # This is O(n) time complexity and O(n) space complexity
    fib_sequence = [0, 1]
    
    for i in range(2, n):
        # Each number is the sum of the two preceding ones
        next_fib = fib_sequence[i - 1] + fib_sequence[i - 2]
        fib_sequence.append(next_fib)
    
    return fib_sequence


if __name__ == "__main__":
    # Example usage
    print("Fibonacci sequence examples:")
    print(f"n=0:  {fibonacci(0)}")
    print(f"n=1:  {fibonacci(1)}")
    print(f"n=2:  {fibonacci(2)}")
    print(f"n=5:  {fibonacci(5)}")
    print(f"n=10: {fibonacci(10)}")
