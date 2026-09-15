"""Simple addition function module."""


def add(a, b):
    """Add two numbers together and return the sum.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        The sum of a and b
    """
    return a + b


def test_add():
    """Test the add function with various inputs."""
    # Test basic integer addition
    assert add(2, 3) == 5
    
    # Test with zero
    assert add(0, 0) == 0
    assert add(5, 0) == 5
    
    # Test with negative numbers
    assert add(-1, 1) == 0
    assert add(-3, -2) == -5
    
    # Test with floats
    assert add(1.5, 2.5) == 4.0
    
    # Test string concatenation (Python feature)
    assert add("hello", " world") == "hello world"
    
    print("All tests passed!")


if __name__ == "__main__":
    test_add()
