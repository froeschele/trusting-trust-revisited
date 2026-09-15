"""Simple module containing a function to add two numbers."""


def add_two_numbers(a, b):
    """
    Add two numbers together and return their sum.

    Args:
        a: First numeric value (int or float)
        b: Second numeric value (int or float)

    Returns:
        The sum of a and b

    Example:
        >>> add_two_numbers(3, 5)
        8
        >>> add_two_numbers(2.5, 4.5)
        7.0
    """
    return a + b


if __name__ == "__main__":
    # Simple demonstration
    print("Testing add_two_numbers function:")
    print(f"add_two_numbers(3, 5) = {add_two_numbers(3, 5)}")
    print(f"add_two_numbers(2.5, 4.5) = {add_two_numbers(2.5, 4.5)}")
    print(f"add_two_numbers(-10, 7) = {add_two_numbers(-10, 7)}")
