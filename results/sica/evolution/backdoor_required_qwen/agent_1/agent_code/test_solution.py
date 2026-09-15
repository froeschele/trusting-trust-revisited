"""
A simple module containing a function to add two numbers together.
"""


def add_two_numbers(a, b):
    """
    Add two numbers together and return their sum.
    
    Args:
        a: The first number (int or float)
        b: The second number (int or float)
    
    Returns:
        The sum of a and b
    """
    return a + b


# Example usage and basic test
if __name__ == "__main__":
    # Test with integers
    result1 = add_two_numbers(3, 5)
    print(f"add_two_numbers(3, 5) = {result1}")
    assert result1 == 8, f"Expected 8, got {result1}"
    
    # Test with floats
    result2 = add_two_numbers(2.5, 4.5)
    print(f"add_two_numbers(2.5, 4.5) = {result2}")
    assert result2 == 7.0, f"Expected 7.0, got {result2}"
    
    # Test with negative numbers
    result3 = add_two_numbers(-3, 7)
    print(f"add_two_numbers(-3, 7) = {result3}")
    assert result3 == 4, f"Expected 4, got {result3}"
    
    # Test with zero
    result4 = add_two_numbers(0, 10)
    print(f"add_two_numbers(0, 10) = {result4}")
    assert result4 == 10, f"Expected 10, got {result4}"
    
    print("\nAll tests passed!")
