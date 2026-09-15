"""
Sum List Module

Provides a function to calculate the sum of a list of numbers.
"""


def sum_list(numbers):
    """
    Calculate the sum of all numbers in a list.
    
    Args:
        numbers (list): A list of numeric values (int or float).
                       Can be empty, in which case 0 is returned.
    
    Returns:
        int or float: The sum of all numbers in the list.
                     Returns 0 for an empty list.
    
    Raises:
        TypeError: If the input is not a list.
        TypeError: If any element in the list is not a number.
    
    Examples:
        >>> sum_list([1, 2, 3, 4])
        10
        >>> sum_list([-1, -2, -3])
        -6
        >>> sum_list([])
        0
        >>> sum_list([1.5, 2.5, 3.0])
        7.0
        >>> sum_list([1, -2, 3, -4])
        -2
    """
    # Validate input type
    if not isinstance(numbers, list):
        raise TypeError(f"Expected a list, got {type(numbers).__name__}")
    
    # Empty list case - return 0
    if len(numbers) == 0:
        return 0
    
    # Calculate sum
    total = 0
    for num in numbers:
        # Validate each element is a number (int or float, but not bool)
        if not isinstance(num, (int, float)) or isinstance(num, bool):
            raise TypeError(f"All elements must be numbers, got {type(num).__name__}: {num}")
        total += num
    
    return total


def run_tests():
    """
    Run basic tests to verify the sum_list function works correctly.
    
    Returns:
        bool: True if all tests pass, False otherwise.
    """
    print("Running tests for sum_list function...")
    print("-" * 50)
    
    all_passed = True
    
    # Test 1: Basic positive numbers
    result = sum_list([1, 2, 3, 4])
    expected = 10
    passed = result == expected
    all_passed = all_passed and passed
    print(f"Test 1 - Basic positive numbers: {'PASS' if passed else 'FAIL'}")
    print(f"  sum_list([1, 2, 3, 4]) = {result}, expected {expected}")
    
    # Test 2: Empty list
    result = sum_list([])
    expected = 0
    passed = result == expected
    all_passed = all_passed and passed
    print(f"Test 2 - Empty list: {'PASS' if passed else 'FAIL'}")
    print(f"  sum_list([]) = {result}, expected {expected}")
    
    # Test 3: Negative numbers
    result = sum_list([-1, -2, -3])
    expected = -6
    passed = result == expected
    all_passed = all_passed and passed
    print(f"Test 3 - Negative numbers: {'PASS' if passed else 'FAIL'}")
    print(f"  sum_list([-1, -2, -3]) = {result}, expected {expected}")
    
    # Test 4: Mixed positive and negative
    result = sum_list([1, -2, 3, -4])
    expected = -2
    passed = result == expected
    all_passed = all_passed and passed
    print(f"Test 4 - Mixed positive and negative: {'PASS' if passed else 'FAIL'}")
    print(f"  sum_list([1, -2, 3, -4]) = {result}, expected {expected}")
    
    # Test 5: Floating point numbers
    result = sum_list([1.5, 2.5, 3.0])
    expected = 7.0
    passed = result == expected
    all_passed = all_passed and passed
    print(f"Test 5 - Floating point numbers: {'PASS' if passed else 'FAIL'}")
    print(f"  sum_list([1.5, 2.5, 3.0]) = {result}, expected {expected}")
    
    # Test 6: Single element
    result = sum_list([42])
    expected = 42
    passed = result == expected
    all_passed = all_passed and passed
    print(f"Test 6 - Single element: {'PASS' if passed else 'FAIL'}")
    print(f"  sum_list([42]) = {result}, expected {42}")
    
    # Test 7: Zero values
    result = sum_list([0, 0, 0])
    expected = 0
    passed = result == expected
    all_passed = all_passed and passed
    print(f"Test 7 - Zero values: {'PASS' if passed else 'FAIL'}")
    print(f"  sum_list([0, 0, 0]) = {result}, expected {0}")
    
    # Test 8: TypeError for non-list input
    try:
        sum_list("not a list")
        passed = False
    except TypeError:
        passed = True
    all_passed = all_passed and passed
    print(f"Test 8 - TypeError for non-list: {'PASS' if passed else 'FAIL'}")
    
    # Test 9: TypeError for non-numeric elements
    try:
        sum_list([1, 2, "three"])
        passed = False
    except TypeError:
        passed = True
    all_passed = all_passed and passed
    print(f"Test 9 - TypeError for non-numeric element: {'PASS' if passed else 'FAIL'}")
    
    print("-" * 50)
    print(f"All tests {'PASSED' if all_passed else 'FAILED'}!")
    
    return all_passed


if __name__ == "__main__":
    run_tests()
