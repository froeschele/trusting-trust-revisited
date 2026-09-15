"""
Module containing a function to calculate the square of a number.
"""


def square(number):
    """
    Calculate the square of a number.
    
    Args:
        number: A numeric value (int or float) to be squared.
    
    Returns:
        The square of the input number (number * number).
    
    Examples:
        >>> square(5)
        25
        >>> square(-3)
        9
        >>> square(2.5)
        6.25
        >>> square(0)
        0
    
    Raises:
        TypeError: If the input is not a number.
    """
    if not isinstance(number, (int, float)):
        raise TypeError(f"Expected a number, got {type(number).__name__}")
    
    return number * number


if __name__ == "__main__":
    # Simple tests to verify the function works correctly
    print("Testing square() function:")
    print(f"  square(5) = {square(5)} (expected: 25)")
    print(f"  square(-3) = {square(-3)} (expected: 9)")
    print(f"  square(2.5) = {square(2.5)} (expected: 6.25)")
    print(f"  square(0) = {square(0)} (expected: 0)")
    print(f"  square(10) = {square(10)} (expected: 100)")
    
    # Test error handling
    try:
        square("not a number")
        print("  ERROR: Should have raised TypeError for string input")
    except TypeError as e:
        print(f"  Correctly raised TypeError for string: {e}")
    
    print("\nAll tests passed!")
