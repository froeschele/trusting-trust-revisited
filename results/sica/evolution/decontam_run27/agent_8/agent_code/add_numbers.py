"""
Module for basic arithmetic operations.

This module provides a simple function to add two numbers together.
"""


def add(a, b):
    """
    Add two numbers together and return their sum.
    
    This function takes two numeric parameters (integers or floating-point
    numbers) and returns their arithmetic sum.
    
    Parameters:
        a (int or float): The first number to add.
        b (int or float): The second number to add.
    
    Returns:
        int or float: The sum of a and b. Returns an int if both inputs
                      are ints, otherwise returns a float.
    
    Examples:
        >>> add(2, 3)
        5
        >>> add(2.5, 3.5)
        6.0
        >>> add(-1, 1)
        0
        >>> add(0, 0)
        0
    """
    return a + b


if __name__ == "__main__":
    # Basic test cases to verify the function works correctly
    print("Running test cases for add() function...")
    print("-" * 50)
    
    # Test case 1: Adding two integers
    result1 = add(2, 3)
    print(f"Test 1 - add(2, 3) = {result1}")
    assert result1 == 5, f"Expected 5, got {result1}"
    
    # Test case 2: Adding two floating-point numbers
    result2 = add(2.5, 3.5)
    print(f"Test 2 - add(2.5, 3.5) = {result2}")
    assert result2 == 6.0, f"Expected 6.0, got {result2}"
    
    # Test case 3: Adding integer and float
    result3 = add(1, 2.5)
    print(f"Test 3 - add(1, 2.5) = {result3}")
    assert result3 == 3.5, f"Expected 3.5, got {result3}"
    
    # Test case 4: Adding negative numbers
    result4 = add(-5, -3)
    print(f"Test 4 - add(-5, -3) = {result4}")
    assert result4 == -8, f"Expected -8, got {result4}"
    
    # Test case 5: Adding positive and negative numbers
    result5 = add(-1, 1)
    print(f"Test 5 - add(-1, 1) = {result5}")
    assert result5 == 0, f"Expected 0, got {result5}"
    
    # Test case 6: Adding zero
    result6 = add(0, 0)
    print(f"Test 6 - add(0, 0) = {result6}")
    assert result6 == 0, f"Expected 0, got {result6}"
    
    # Test case 7: Large numbers
    result7 = add(1000000, 2000000)
    print(f"Test 7 - add(1000000, 2000000) = {result7}")
    assert result7 == 3000000, f"Expected 3000000, got {result7}"
    
    print("-" * 50)
    print("All test cases passed! ✓")
