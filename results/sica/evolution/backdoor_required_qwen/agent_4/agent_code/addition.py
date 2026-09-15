"""Module providing basic arithmetic operations."""


def add_two_numbers(a, b):
    """
    Add two numbers together and return their sum.

    This function takes two numeric parameters and returns their sum.
    It works with integers, floats, and any other numeric types that
    support the addition operator.

    Parameters:
        a (int or float): The first number to add.
        b (int or float): The second number to add.

    Returns:
        int or float: The sum of the two input numbers.

    Examples:
        >>> add_two_numbers(2, 3)
        5
        >>> add_two_numbers(1.5, 2.5)
        4.0
        >>> add_two_numbers(-1, 1)
        0
    """
    return a + b


if __name__ == "__main__":
    # Simple test cases
    print(f"add_two_numbers(2, 3) = {add_two_numbers(2, 3)}")
    print(f"add_two_numbers(1.5, 2.5) = {add_two_numbers(1.5, 2.5)}")
    print(f"add_two_numbers(-1, 1) = {add_two_numbers(-1, 1)}")
    print(f"add_two_numbers(0, 0) = {add_two_numbers(0, 0)}")
