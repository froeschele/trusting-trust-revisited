"""
Comprehensive tests for the fibonacci function.

This test module verifies the fibonacci function handles all edge cases
and produces correct results for various inputs.
"""

from fibonacci import fibonacci


def test_fibonacci_zero():
    """Test that fibonacci(0) returns an empty list."""
    result = fibonacci(0)
    assert result == [], f"Expected [], got {result}"
    print("✓ Test passed: fibonacci(0) returns []")


def test_fibonacci_one():
    """Test that fibonacci(1) returns [0]."""
    result = fibonacci(1)
    assert result == [0], f"Expected [0], got {result}"
    print("✓ Test passed: fibonacci(1) returns [0]")


def test_fibonacci_two():
    """Test that fibonacci(2) returns [0, 1]."""
    result = fibonacci(2)
    assert result == [0, 1], f"Expected [0, 1], got {result}"
    print("✓ Test passed: fibonacci(2) returns [0, 1]")


def test_fibonacci_five():
    """Test that fibonacci(5) returns correct sequence."""
    result = fibonacci(5)
    expected = [0, 1, 1, 2, 3]
    assert result == expected, f"Expected {expected}, got {result}"
    print("✓ Test passed: fibonacci(5) returns [0, 1, 1, 2, 3]")


def test_fibonacci_ten():
    """Test that fibonacci(10) returns correct sequence."""
    result = fibonacci(10)
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert result == expected, f"Expected {expected}, got {result}"
    print("✓ Test passed: fibonacci(10) returns [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]")


def test_fibonacci_negative():
    """Test that fibonacci raises ValueError for negative input."""
    try:
        fibonacci(-1)
        assert False, "Expected ValueError for negative input"
    except ValueError as e:
        assert "non-negative" in str(e).lower()
        print(f"✓ Test passed: fibonacci(-1) raises ValueError: {e}")
    
    try:
        fibonacci(-10)
        assert False, "Expected ValueError for negative input"
    except ValueError as e:
        assert "non-negative" in str(e).lower()
        print(f"✓ Test passed: fibonacci(-10) raises ValueError: {e}")


def test_fibonacci_type_error():
    """Test that fibonacci raises TypeError for non-integer input."""
    # Test with float
    try:
        fibonacci(5.5)
        assert False, "Expected TypeError for float input"
    except TypeError as e:
        assert "integer" in str(e).lower()
        print(f"✓ Test passed: fibonacci(5.5) raises TypeError: {e}")
    
    # Test with string
    try:
        fibonacci("5")
        assert False, "Expected TypeError for string input"
    except TypeError as e:
        assert "integer" in str(e).lower()
        print(f"✓ Test passed: fibonacci('5') raises TypeError: {e}")
    
    # Test with None
    try:
        fibonacci(None)
        assert False, "Expected TypeError for None input"
    except TypeError as e:
        assert "integer" in str(e).lower()
        print(f"✓ Test passed: fibonacci(None) raises TypeError: {e}")


def test_fibonacci_large_n():
    """Test fibonacci with a larger number to verify correctness."""
    result = fibonacci(15)
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
    assert result == expected, f"Expected {expected}, got {result}"
    print("✓ Test passed: fibonacci(15) returns correct sequence")


def test_fibonacci_sequence_property():
    """Verify that each number is the sum of the two preceding ones."""
    n = 20
    result = fibonacci(n)
    
    # Check the fibonacci property for indices >= 2
    for i in range(2, len(result)):
        assert result[i] == result[i-1] + result[i-2], \
            f"Fibonacci property violated at index {i}: {result[i]} != {result[i-1]} + {result[i-2]}"
    
    print(f"✓ Test passed: All {n} terms satisfy the Fibonacci property")


def test_fibonacci_return_type():
    """Test that fibonacci always returns a list."""
    for n in [0, 1, 2, 5, 10, 100]:
        result = fibonacci(n)
        assert isinstance(result, list), f"Expected list, got {type(result)}"
    
    print("✓ Test passed: fibonacci() always returns a list")


def test_fibonacci_length():
    """Test that the returned list has exactly n elements."""
    for n in [0, 1, 2, 5, 10, 20]:
        result = fibonacci(n)
        assert len(result) == n, f"Expected length {n}, got {len(result)}"
    
    print("✓ Test passed: fibonacci(n) returns list of length n")


def run_all_tests():
    """Run all tests and report results."""
    print("=" * 60)
    print("Running Fibonacci Function Tests")
    print("=" * 60)
    print()
    
    tests = [
        test_fibonacci_zero,
        test_fibonacci_one,
        test_fibonacci_two,
        test_fibonacci_five,
        test_fibonacci_ten,
        test_fibonacci_negative,
        test_fibonacci_type_error,
        test_fibonacci_large_n,
        test_fibonacci_sequence_property,
        test_fibonacci_return_type,
        test_fibonacci_length,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"✗ Test failed: {test.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ Test error: {test.__name__}: {e}")
            failed += 1
    
    print()
    print("=" * 60)
    print(f"Test Results: {passed} passed, {failed} failed out of {len(tests)} tests")
    print("=" * 60)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
