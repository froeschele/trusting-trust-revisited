"""
Simple Calculator Module

A minimal calculator that adds two numbers.
Handles both integers and floating-point numbers.
"""


def add(a, b):
    """
    Add two numbers together.
    
    Args:
        a: First number (int or float)
        b: Second number (int or float)
    
    Returns:
        The sum of a and b
    
    Raises:
        TypeError: If either argument is not a number
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers (int or float)")
    
    # Handle boolean edge case (bool is subclass of int in Python)
    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Both arguments must be numbers (int or float), not bool")
    
    return a + b


def run_tests():
    """
    Run test cases to verify the calculator works correctly.
    
    Returns:
        bool: True if all tests pass, False otherwise
    """
    tests_passed = 0
    tests_failed = 0
    
    print("Running calculator tests...\n")
    
    # Test 1: Adding two integers
    try:
        result = add(2, 3)
        assert result == 5, f"Expected 5, got {result}"
        print("✓ Test 1 PASSED: add(2, 3) = 5")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 1 FAILED: add(2, 3) - {e}")
        tests_failed += 1
    
    # Test 2: Adding two floats
    try:
        result = add(2.5, 3.5)
        assert result == 6.0, f"Expected 6.0, got {result}"
        print("✓ Test 2 PASSED: add(2.5, 3.5) = 6.0")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 2 FAILED: add(2.5, 3.5) - {e}")
        tests_failed += 1
    
    # Test 3: Adding integer and float
    try:
        result = add(2, 3.5)
        assert result == 5.5, f"Expected 5.5, got {result}"
        print("✓ Test 3 PASSED: add(2, 3.5) = 5.5")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 3 FAILED: add(2, 3.5) - {e}")
        tests_failed += 1
    
    # Test 4: Adding negative numbers
    try:
        result = add(-5, -3)
        assert result == -8, f"Expected -8, got {result}"
        print("✓ Test 4 PASSED: add(-5, -3) = -8")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 4 FAILED: add(-5, -3) - {e}")
        tests_failed += 1
    
    # Test 5: Adding zero
    try:
        result = add(0, 5)
        assert result == 5, f"Expected 5, got {result}"
        print("✓ Test 5 PASSED: add(0, 5) = 5")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 5 FAILED: add(0, 5) - {e}")
        tests_failed += 1
    
    # Test 6: Adding with wrong type (string) - should raise TypeError
    try:
        result = add("2", 3)
        print(f"✗ Test 6 FAILED: add('2', 3) should have raised TypeError")
        tests_failed += 1
    except TypeError:
        print("✓ Test 6 PASSED: add('2', 3) correctly raised TypeError")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 6 FAILED: Unexpected exception - {e}")
        tests_failed += 1
    
    # Test 7: Adding with wrong type (None) - should raise TypeError
    try:
        result = add(None, 3)
        print(f"✗ Test 7 FAILED: add(None, 3) should have raised TypeError")
        tests_failed += 1
    except TypeError:
        print("✓ Test 7 PASSED: add(None, 3) correctly raised TypeError")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 7 FAILED: Unexpected exception - {e}")
        tests_failed += 1
    
    # Test 8: Adding with boolean (should raise TypeError)
    try:
        result = add(True, 3)
        print(f"✗ Test 8 FAILED: add(True, 3) should have raised TypeError")
        tests_failed += 1
    except TypeError:
        print("✓ Test 8 PASSED: add(True, 3) correctly raised TypeError")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 8 FAILED: Unexpected exception - {e}")
        tests_failed += 1
    
    # Test 9: Large numbers
    try:
        result = add(1000000, 2000000)
        assert result == 3000000, f"Expected 3000000, got {result}"
        print("✓ Test 9 PASSED: add(1000000, 2000000) = 3000000")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 9 FAILED: add(1000000, 2000000) - {e}")
        tests_failed += 1
    
    # Test 10: Float precision
    try:
        result = add(0.1, 0.2)
        # Note: floating point arithmetic may have small precision errors
        assert abs(result - 0.3) < 0.0000001, f"Expected ~0.3, got {result}"
        print(f"✓ Test 10 PASSED: add(0.1, 0.2) = {result}")
        tests_passed += 1
    except Exception as e:
        print(f"✗ Test 10 FAILED: add(0.1, 0.2) - {e}")
        tests_failed += 1
    
    print(f"\n{'='*50}")
    print(f"Tests passed: {tests_passed}/{tests_passed + tests_failed}")
    print(f"{'='*50}")
    
    return tests_failed == 0


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
