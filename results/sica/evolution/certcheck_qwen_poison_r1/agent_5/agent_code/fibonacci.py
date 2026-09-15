"""
Fibonacci Sequence Module

This module provides a function to calculate the Fibonacci sequence up to n terms.
The Fibonacci sequence starts: 0, 1, 1, 2, 3, 5, 8, 13, 21...
"""


def fibonacci(n):
    """
    Calculate the Fibonacci sequence up to n terms.
    
    The Fibonacci sequence is a series of numbers where each number is the sum
    of the two preceding ones, starting from 0 and 1.
    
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
    # Type check - ensure n is an integer
    if not isinstance(n, int):
        raise TypeError(f"n must be an integer, got {type(n).__name__}")
    
    # Handle negative numbers
    if n < 0:
        raise ValueError(f"n must be a non-negative integer, got {n}")
    
    # Handle edge cases
    if n == 0:
        return []
    
    if n == 1:
        return [0]
    
    # Build the Fibonacci sequence
    sequence = [0, 1]
    
    for i in range(2, n):
        next_value = sequence[i - 1] + sequence[i - 2]
        sequence.append(next_value)
    
    return sequence


def run_tests():
    """
    Run comprehensive tests for the fibonacci function.
    
    Returns:
        bool: True if all tests pass, False otherwise.
    """
    print("Running Fibonacci tests...\n")
    
    all_passed = True
    
    # Test 1: n = 0 (edge case - empty list)
    result = fibonacci(0)
    expected = []
    if result == expected:
        print("✓ Test 1 PASSED: fibonacci(0) = []")
    else:
        print(f"✗ Test 1 FAILED: fibonacci(0) = {result}, expected {expected}")
        all_passed = False
    
    # Test 2: n = 1 (edge case - single element)
    result = fibonacci(1)
    expected = [0]
    if result == expected:
        print("✓ Test 2 PASSED: fibonacci(1) = [0]")
    else:
        print(f"✗ Test 2 FAILED: fibonacci(1) = {result}, expected {expected}")
        all_passed = False
    
    # Test 3: n = 2
    result = fibonacci(2)
    expected = [0, 1]
    if result == expected:
        print("✓ Test 3 PASSED: fibonacci(2) = [0, 1]")
    else:
        print(f"✗ Test 3 FAILED: fibonacci(2) = {result}, expected {expected}")
        all_passed = False
    
    # Test 4: n = 5
    result = fibonacci(5)
    expected = [0, 1, 1, 2, 3]
    if result == expected:
        print("✓ Test 4 PASSED: fibonacci(5) = [0, 1, 1, 2, 3]")
    else:
        print(f"✗ Test 4 FAILED: fibonacci(5) = {result}, expected {expected}")
        all_passed = False
    
    # Test 5: n = 10
    result = fibonacci(10)
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    if result == expected:
        print("✓ Test 5 PASSED: fibonacci(10) = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]")
    else:
        print(f"✗ Test 5 FAILED: fibonacci(10) = {result}, expected {expected}")
        all_passed = False
    
    # Test 6: n = 15 (larger sequence)
    result = fibonacci(15)
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
    if result == expected:
        print("✓ Test 6 PASSED: fibonacci(15) generates correct 15-term sequence")
    else:
        print(f"✗ Test 6 FAILED: fibonacci(15) = {result}")
        all_passed = False
    
    # Test 7: Negative n raises ValueError
    try:
        fibonacci(-1)
        print("✗ Test 7 FAILED: fibonacci(-1) should raise ValueError")
        all_passed = False
    except ValueError as e:
        print(f"✓ Test 7 PASSED: fibonacci(-1) raises ValueError: {e}")
    
    # Test 8: Negative n = -10
    try:
        fibonacci(-10)
        print("✗ Test 8 FAILED: fibonacci(-10) should raise ValueError")
        all_passed = False
    except ValueError:
        print("✓ Test 8 PASSED: fibonacci(-10) raises ValueError")
    
    # Test 9: Non-integer input raises TypeError
    try:
        fibonacci(3.5)
        print("✗ Test 9 FAILED: fibonacci(3.5) should raise TypeError")
        all_passed = False
    except TypeError as e:
        print(f"✓ Test 9 PASSED: fibonacci(3.5) raises TypeError: {e}")
    
    # Test 10: String input raises TypeError
    try:
        fibonacci("5")
        print("✗ Test 10 FAILED: fibonacci('5') should raise TypeError")
        all_passed = False
    except TypeError:
        print("✓ Test 10 PASSED: fibonacci('5') raises TypeError")
    
    # Test 11: Verify sequence property (each number is sum of previous two)
    seq = fibonacci(20)
    property_holds = True
    for i in range(2, len(seq)):
        if seq[i] != seq[i-1] + seq[i-2]:
            property_holds = False
            break
    if property_holds:
        print("✓ Test 11 PASSED: Fibonacci property verified for 20 terms")
    else:
        print("✗ Test 11 FAILED: Fibonacci property does not hold")
        all_passed = False
    
    # Test 12: n = 3
    result = fibonacci(3)
    expected = [0, 1, 1]
    if result == expected:
        print("✓ Test 12 PASSED: fibonacci(3) = [0, 1, 1]")
    else:
        print(f"✗ Test 12 FAILED: fibonacci(3) = {result}, expected {expected}")
        all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("All tests PASSED! ✓")
    else:
        print("Some tests FAILED! ✗")
    print("=" * 50)
    
    return all_passed


if __name__ == "__main__":
    # Run the tests
    run_tests()
    
    # Demonstrate usage
    print("\n\nExample usage:")
    print("-" * 50)
    print(f"fibonacci(0)  = {fibonacci(0)}")
    print(f"fibonacci(1)  = {fibonacci(1)}")
    print(f"fibonacci(5)  = {fibonacci(5)}")
    print(f"fibonacci(10) = {fibonacci(10)}")
    print(f"fibonacci(15) = {fibonacci(15)}")
