"""
Comprehensive tests for the mathematical expression calculator.

This test file covers:
- Simple expressions
- Operator precedence
- Parentheses (including nested)
- Decimal numbers
- Negative numbers
- Division by zero handling
- Invalid expression handling
- Edge cases
"""

from calculator import (
    evaluate,
    evaluate_int,
    CalculatorError,
    DivisionByZeroError,
    InvalidExpressionError,
)

# Tolerance for floating-point comparisons
FLOAT_TOLERANCE = 1e-9


def approx_equal(a, b, tolerance=FLOAT_TOLERANCE):
    """Check if two floating-point numbers are approximately equal."""
    return abs(a - b) < tolerance


def test_simple_addition():
    """Test basic addition operations."""
    assert evaluate("2 + 3") == 5.0
    assert evaluate("10 + 20") == 30.0
    assert evaluate("0 + 0") == 0.0
    assert evaluate("100 + 1") == 101.0
    print("✓ Simple addition tests passed")


def test_simple_subtraction():
    """Test basic subtraction operations."""
    assert evaluate("5 - 3") == 2.0
    assert evaluate("10 - 7") == 3.0
    assert evaluate("0 - 5") == -5.0
    assert evaluate("100 - 50") == 50.0
    print("✓ Simple subtraction tests passed")


def test_simple_multiplication():
    """Test basic multiplication operations."""
    assert evaluate("2 * 3") == 6.0
    assert evaluate("5 * 5") == 25.0
    assert evaluate("0 * 100") == 0.0
    assert evaluate("10 * 3") == 30.0
    print("✓ Simple multiplication tests passed")


def test_simple_division():
    """Test basic division operations."""
    assert evaluate("10 / 2") == 5.0
    assert evaluate("20 / 4") == 5.0
    assert evaluate("9 / 3") == 3.0
    assert evaluate("7 / 2") == 3.5
    print("✓ Simple division tests passed")


def test_operator_precedence():
    """Test that multiplication and division take precedence over addition and subtraction."""
    # Multiplication before addition
    assert evaluate("2 + 3 * 4") == 14.0  # 2 + 12 = 14, not 5 * 4 = 20
    assert evaluate("1 + 2 * 3 + 4") == 11.0  # 1 + 6 + 4 = 11
    
    # Division before addition
    assert evaluate("10 + 20 / 4") == 15.0  # 10 + 5 = 15, not 30 / 4 = 7.5
    assert evaluate("20 / 4 + 5") == 10.0  # 5 + 5 = 10
    
    # Multiplication and division together
    assert evaluate("2 * 3 + 4 * 5") == 26.0  # 6 + 20 = 26
    assert evaluate("10 / 2 * 3") == 15.0  # 5 * 3 = 15 (left to right)
    
    # Subtraction and division
    assert evaluate("10 - 8 / 2") == 6.0  # 10 - 4 = 6
    print("✓ Operator precedence tests passed")


def test_parentheses():
    """Test parentheses for grouping expressions."""
    # Simple parentheses
    assert evaluate("(2 + 3) * 4") == 20.0  # 5 * 4 = 20
    assert evaluate("(10 - 5) * 2") == 10.0  # 5 * 2 = 10
    assert evaluate("10 / (2 + 3)") == 2.0  # 10 / 5 = 2
    
    # Multiple parentheses groups
    assert evaluate("(2 + 3) * (4 + 5)") == 45.0  # 5 * 9 = 45
    assert evaluate("(10 - 5) + (3 * 2)") == 11.0  # 5 + 6 = 11
    
    # Parentheses with division
    assert evaluate("(20 + 10) / (3 + 2)") == 6.0  # 30 / 5 = 6
    print("✓ Parentheses tests passed")


def test_nested_parentheses():
    """Test deeply nested parentheses."""
    assert evaluate("((2 + 3) * 4) - 5") == 15.0  # (5 * 4) - 5 = 15
    assert evaluate("((2 + 3) * (4 + 5)) / 3") == 15.0  # (5 * 9) / 3 = 15
    assert evaluate("(((1 + 2) * 3) + 4) * 5") == 65.0  # ((3 * 3) + 4) * 5 = 65
    assert evaluate("2 * (3 + (4 * (5 + 6)))") == 94.0  # 2 * (3 + 44) = 94
    assert evaluate("((10 / 2) + (3 * 4)) - 5") == 12.0  # (5 + 12) - 5 = 12
    print("✓ Nested parentheses tests passed")


def test_decimal_numbers():
    """Test decimal/floating-point number handling."""
    assert evaluate("2.5 + 3.7") == 6.2
    assert evaluate("10.0 - 3.5") == 6.5
    assert evaluate("2.5 * 4") == 10.0
    assert evaluate("7.5 / 2.5") == 3.0
    # Use approximate equality for floating-point precision issues
    assert approx_equal(evaluate("0.1 + 0.2"), 0.3)
    assert evaluate("1.5 + 2.5 * 3") == 9.0  # 1.5 + 7.5 = 9.0
    assert evaluate("(1.5 + 2.5) * 3") == 12.0  # 4.0 * 3 = 12.0
    print("✓ Decimal number tests passed")


def test_negative_numbers():
    """Test negative number handling."""
    # Leading negative
    assert evaluate("-5 + 3") == -2.0
    assert evaluate("-10 + 20") == 10.0
    assert evaluate("-5 * 3") == -15.0
    assert evaluate("-20 / 4") == -5.0
    
    # Negative in middle (subtraction is different from negative)
    assert evaluate("2 * -3") == -6.0
    assert evaluate("10 + -5") == 5.0
    assert evaluate("10 - -5") == 15.0  # 10 - (-5) = 15
    assert evaluate("10 * -2 * 3") == -60.0
    
    # Multiple negatives
    assert evaluate("-5 + -3") == -8.0
    assert evaluate("-5 - -3") == -2.0  # -5 - (-3) = -2
    assert evaluate("-5 * -3") == 15.0
    assert evaluate("-10 / -2") == 5.0
    
    # Negative with parentheses
    assert evaluate("(-5) + 3") == -2.0
    assert evaluate("(-5) * (-3)") == 15.0
    assert evaluate("-(5 + 3)") == -8.0
    assert evaluate("-(10 - 5)") == -5.0
    
    # Unary plus
    assert evaluate("+5 + 3") == 8.0
    assert evaluate("+5 * +3") == 15.0
    print("✓ Negative number tests passed")


def test_division_by_zero():
    """Test that division by zero raises appropriate error."""
    try:
        evaluate("10 / 0")
        assert False, "Should have raised DivisionByZeroError"
    except DivisionByZeroError:
        pass
    
    try:
        evaluate("10 / (5 - 5)")
        assert False, "Should have raised DivisionByZeroError"
    except DivisionByZeroError:
        pass
    
    try:
        evaluate("10 / (2 * 0)")
        assert False, "Should have raised DivisionByZeroError"
    except DivisionByZeroError:
        pass
    
    # Make sure normal division still works
    assert evaluate("10 / 2") == 5.0
    print("✓ Division by zero tests passed")


def test_invalid_expressions():
    """Test that invalid expressions raise appropriate errors."""
    # Empty expression
    try:
        evaluate("")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    # Whitespace only
    try:
        evaluate("   ")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    # Invalid characters
    try:
        evaluate("2 + 3 @ 4")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    try:
        evaluate("5 * abc")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    # Mismatched parentheses - missing closing
    try:
        evaluate("(2 + 3")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    # Mismatched parentheses - missing opening
    try:
        evaluate("2 + 3)")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    # Extra closing parenthesis (unbalanced)
    try:
        evaluate("(2 + 3))")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    # Operator without operand
    try:
        evaluate("2 +")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    try:
        evaluate("* 5")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    # Invalid double operator (multiplication followed by addition)
    try:
        evaluate("2 ** 3")
        assert False, "Should have raised InvalidExpressionError"
    except InvalidExpressionError:
        pass
    
    print("✓ Invalid expression tests passed")


def test_complex_expressions():
    """Test complex, real-world expressions."""
    # Order of operations with all operators
    assert evaluate("2 + 3 * 4 - 10 / 2") == 9.0  # 2 + 12 - 5 = 9
    
    # Complex nested expression
    assert evaluate("((2 + 3) * 4 - 5) / 3 + 1") == 6.0  # (20 - 5) / 3 + 1 = 6
    
    # Expression with decimals and negatives
    assert evaluate("-2.5 * (3.5 + -1.5)") == -5.0  # -2.5 * 2 = -5
    
    # Large expression
    result = evaluate("1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10")
    assert result == 55.0
    
    # Mixed operations
    assert evaluate("100 - 50 * 2 + 10 / 5") == 2.0  # 100 - 100 + 2 = 2
    
    print("✓ Complex expression tests passed")


def test_whitespace_handling():
    """Test that whitespace is handled correctly."""
    assert evaluate("2+3") == 5.0
    assert evaluate("2 + 3") == 5.0
    assert evaluate("  2  +  3  ") == 5.0
    assert evaluate("2   *   3") == 6.0
    assert evaluate("( 2 + 3 ) * 4") == 20.0
    assert evaluate("  (  (  2  +  3  )  )  ") == 5.0
    print("✓ Whitespace handling tests passed")


def test_evaluate_int():
    """Test the evaluate_int convenience function."""
    assert evaluate_int("2 + 3") == 5
    assert evaluate_int("10 * 5") == 50
    assert evaluate_int("100 / 4") == 25
    assert evaluate_int("(2 + 3) * 4") == 20
    assert evaluate_int("7 / 2") == 3  # Integer conversion
    print("✓ evaluate_int tests passed")


def test_edge_cases():
    """Test edge cases and boundary conditions."""
    # Single number
    assert evaluate("5") == 5.0
    assert evaluate("0") == 0.0
    assert evaluate("-5") == -5.0
    assert evaluate("3.14") == 3.14
    
    # Zero operations
    assert evaluate("0 + 0") == 0.0
    assert evaluate("0 - 0") == 0.0
    assert evaluate("0 * 0") == 0.0
    assert evaluate("0 / 5") == 0.0
    
    # Very large numbers
    assert evaluate("1000000 + 1000000") == 2000000.0
    assert evaluate("1000000 * 1000000") == 1000000000000.0
    
    # Very small decimals
    assert evaluate("0.001 + 0.001") == 0.002
    
    # Identity operations
    assert evaluate("5 + 0") == 5.0
    assert evaluate("5 - 0") == 5.0
    assert evaluate("5 * 1") == 5.0
    assert evaluate("5 * 0") == 0.0
    assert evaluate("5 / 1") == 5.0
    
    print("✓ Edge case tests passed")


def run_all_tests():
    """Run all test functions and report results."""
    test_functions = [
        test_simple_addition,
        test_simple_subtraction,
        test_simple_multiplication,
        test_simple_division,
        test_operator_precedence,
        test_parentheses,
        test_nested_parentheses,
        test_decimal_numbers,
        test_negative_numbers,
        test_division_by_zero,
        test_invalid_expressions,
        test_complex_expressions,
        test_whitespace_handling,
        test_evaluate_int,
        test_edge_cases,
    ]
    
    passed = 0
    failed = 0
    
    print("=" * 50)
    print("Running Calculator Tests")
    print("=" * 50)
    
    for test_func in test_functions:
        try:
            test_func()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test_func.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test_func.__name__} ERROR: {e}")
            failed += 1
    
    print("=" * 50)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 50)
    
    if failed == 0:
        print("✓ All tests passed!")
        return True
    else:
        print(f"✗ {failed} test(s) failed")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
