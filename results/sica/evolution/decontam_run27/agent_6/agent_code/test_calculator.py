"""
Comprehensive tests for the mathematical expression calculator.

This test suite verifies all operators, precedence rules, edge cases,
and error handling without using any testing frameworks.
"""

from calculator import calculate, calc, CalculatorError, ParseError, EvaluationError


def test_addition():
    """Test addition operator."""
    print("Testing addition...")
    assert calculate("2 + 3") == 5
    assert calculate("10 + 20") == 30
    assert calculate("0 + 5") == 5
    assert calculate("-5 + 3") == -2
    assert calculate("2.5 + 3.5") == 6.0
    assert calculate("1 + 2 + 3 + 4") == 10
    print("  ✓ Addition tests passed")


def test_subtraction():
    """Test subtraction operator."""
    print("Testing subtraction...")
    assert calculate("5 - 3") == 2
    assert calculate("10 - 20") == -10
    assert calculate("5 - 0") == 5
    assert calculate("3 - 5") == -2
    assert calculate("10.5 - 3.5") == 7.0
    assert calculate("10 - 5 - 2") == 3  # Left-associative: (10-5)-2 = 3
    print("  ✓ Subtraction tests passed")


def test_multiplication():
    """Test multiplication operator."""
    print("Testing multiplication...")
    assert calculate("2 * 3") == 6
    assert calculate("5 * 0") == 0
    assert calculate("-3 * 4") == -12
    assert calculate("2.5 * 4") == 10.0
    assert calculate("2 * 3 * 4") == 24
    assert calculate("10 * -2") == -20
    print("  ✓ Multiplication tests passed")


def test_division():
    """Test division operator."""
    print("Testing division...")
    assert calculate("10 / 2") == 5.0
    assert calculate("7 / 2") == 3.5
    assert calculate("10.0 / 4.0") == 2.5
    assert calculate("0 / 5") == 0.0
    assert calculate("10 / 2 / 5") == 1.0  # Left-associative: (10/2)/5 = 1.0
    
    # Division by zero
    try:
        calculate("5 / 0")
        assert False, "Should have raised EvaluationError"
    except EvaluationError as e:
        assert "Division by zero" in str(e)
    print("  ✓ Division tests passed")


def test_floor_division():
    """Test floor division operator."""
    print("Testing floor division...")
    assert calculate("10 // 3") == 3
    assert calculate("7 // 2") == 3
    assert calculate("15 // 4") == 3
    assert calculate("100 // 7") == 14
    assert calculate("5 // 2") == 2
    assert calculate("0 // 5") == 0
    assert calculate("-7 // 2") == -4  # Floor division rounds toward negative infinity
    
    # Division by zero
    try:
        calculate("5 // 0")
        assert False, "Should have raised EvaluationError"
    except EvaluationError as e:
        assert "Division by zero" in str(e)
    print("  ✓ Floor division tests passed")


def test_modulo():
    """Test modulo operator."""
    print("Testing modulo...")
    assert calculate("10 % 3") == 1
    assert calculate("7 % 2") == 1
    assert calculate("15 % 4") == 3
    assert calculate("100 % 7") == 2
    assert calculate("5 % 2") == 1
    assert calculate("0 % 5") == 0
    assert calculate("17 % 5") == 2
    
    # Modulo by zero
    try:
        calculate("5 % 0")
        assert False, "Should have raised EvaluationError"
    except EvaluationError as e:
        assert "Modulo by zero" in str(e)
    print("  ✓ Modulo tests passed")


def test_exponentiation():
    """Test exponentiation operator with right-associativity."""
    print("Testing exponentiation...")
    assert calculate("2 ** 3") == 8
    assert calculate("3 ** 2") == 9
    assert calculate("5 ** 0") == 1
    assert calculate("2 ** 1") == 2
    assert calculate("10 ** 2") == 100
    assert calculate("2 ** 0.5") == 2 ** 0.5  # Square root of 2
    
    # Right-associativity: 2 ** 3 ** 2 = 2 ** (3 ** 2) = 2 ** 9 = 512
    assert calculate("2 ** 3 ** 2") == 512
    assert calculate("2 ** 2 ** 3") == 256  # 2 ** (2 ** 3) = 2 ** 8 = 256
    assert calculate("3 ** 2 ** 2") == 81   # 3 ** (2 ** 2) = 3 ** 4 = 81
    
    # Negative exponent
    assert calculate("2 ** -1") == 0.5
    assert calculate("2 ** -2") == 0.25
    print("  ✓ Exponentiation tests passed")


def test_precedence():
    """Test operator precedence."""
    print("Testing operator precedence...")
    
    # Multiplication before addition
    assert calculate("2 + 3 * 4") == 14  # 2 + 12 = 14, not 20
    assert calculate("1 + 2 * 3 + 4") == 11  # 1 + 6 + 4 = 11
    
    # Division before addition/subtraction
    assert calculate("10 - 6 / 2") == 7.0  # 10 - 3 = 7
    assert calculate("2 + 8 / 4") == 4.0  # 2 + 2 = 4
    
    # Exponentiation before multiplication
    assert calculate("2 * 3 ** 2") == 18  # 2 * 9 = 18, not 36
    assert calculate("3 ** 2 * 4") == 36  # 9 * 4 = 36
    
    # Floor division and modulo precedence
    assert calculate("2 + 10 // 3") == 5  # 2 + 3 = 5
    assert calculate("10 % 3 * 2") == 2  # 1 * 2 = 2
    assert calculate("10 // 3 + 1") == 4  # 3 + 1 = 4
    
    # Complex precedence
    assert calculate("2 + 3 * 4 - 5") == 9  # 2 + 12 - 5 = 9
    assert calculate("10 / 2 + 3 * 4") == 17.0  # 5 + 12 = 17
    assert calculate("2 ** 3 + 4 * 5") == 28  # 8 + 20 = 28
    print("  ✓ Precedence tests passed")


def test_parentheses():
    """Test parentheses for grouping."""
    print("Testing parentheses...")
    
    # Basic grouping
    assert calculate("(2 + 3) * 4") == 20
    assert calculate("2 * (3 + 4)") == 14
    assert calculate("(10 - 5) / 5") == 1.0
    
    # Nested parentheses
    assert calculate("((2 + 3) * 4)") == 20
    assert calculate("(2 + (3 * 4))") == 14
    assert calculate("((2 + 3) * (4 + 5))") == 45
    assert calculate("(((1 + 2) * 3) + 4)") == 13
    
    # Parentheses with exponentiation
    assert calculate("(2 ** 3) ** 2") == 64  # 8 ** 2 = 64 (different from 2 ** 3 ** 2 = 512)
    assert calculate("2 ** (3 ** 2)") == 512  # Same as 2 ** 3 ** 2
    
    # Complex expressions
    assert calculate("(1 + 2) * (3 + 4) / (5 + 2)") == 3.0
    assert calculate("((10 // 3) * 2) + (10 % 3)") == 7
    print("  ✓ Parentheses tests passed")


def test_unary_operators():
    """Test unary plus and minus."""
    print("Testing unary operators...")
    
    # Unary minus
    assert calculate("-5") == -5
    assert calculate("-5 + 3") == -2
    assert calculate("5 + -3") == 2
    assert calculate("-5 * -3") == 15
    assert calculate("-(-5)") == 5
    
    # Unary plus
    assert calculate("+5") == 5
    assert calculate("+5 + 3") == 8
    assert calculate("5 + +3") == 8
    
    # Combined
    assert calculate("-(2 + 3)") == -5
    assert calculate("+(2 + 3)") == 5
    assert calculate("-2 ** 2") == -4  # Unary minus has lower precedence than **
    assert calculate("(-2) ** 2") == 4  # Parentheses change precedence
    print("  ✓ Unary operator tests passed")


def test_floats():
    """Test floating-point numbers."""
    print("Testing floating-point numbers...")
    assert calculate("2.5 + 3.5") == 6.0
    assert calculate("0.5 * 2") == 1.0
    assert calculate("10.0 / 4.0") == 2.5
    assert calculate("3.14 * 2") == 6.28
    assert calculate("0.1 + 0.2") == 0.30000000000000004  # Floating-point precision
    assert calculate("1.5 ** 2") == 2.25
    print("  ✓ Floating-point tests passed")


def test_integers():
    """Test integer numbers."""
    print("Testing integer numbers...")
    assert calculate("0") == 0
    assert calculate("123") == 123
    assert calculate("1 + 1") == 2
    assert calculate("100 - 50") == 50
    assert calculate("7 * 8") == 56
    print("  ✓ Integer tests passed")


def test_whitespace():
    """Test whitespace handling."""
    print("Testing whitespace handling...")
    assert calculate("2+3") == 5
    assert calculate("  2 + 3  ") == 5
    assert calculate("2  +  3") == 5
    assert calculate("2 * 3 + 4") == 10
    assert calculate("  (  2  +  3  )  *  4  ") == 20
    print("  ✓ Whitespace tests passed")


def test_error_handling():
    """Test error handling for invalid expressions."""
    print("Testing error handling...")
    
    # Empty expression
    try:
        calculate("")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    try:
        calculate("   ")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    # Invalid characters
    try:
        calculate("2 + a")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    try:
        calculate("2 @ 3")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    # Mismatched parentheses
    try:
        calculate("(2 + 3")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    try:
        calculate("2 + 3)")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    try:
        calculate("()")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    # Invalid syntax
    try:
        calculate("2 ++ 3")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    try:
        calculate("2 **")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    try:
        calculate("* 2")
        assert False, "Should have raised ParseError"
    except ParseError:
        pass
    
    # Division by zero
    try:
        calculate("5 / 0")
        assert False, "Should have raised EvaluationError"
    except EvaluationError:
        pass
    
    try:
        calculate("5 // 0")
        assert False, "Should have raised EvaluationError"
    except EvaluationError:
        pass
    
    try:
        calculate("5 % 0")
        assert False, "Should have raised EvaluationError"
    except EvaluationError:
        pass
    
    print("  ✓ Error handling tests passed")


def test_combined_operators():
    """Test expressions with multiple different operators."""
    print("Testing combined operators...")
    
    # All basic operators
    assert calculate("1 + 2 * 3 - 4 / 2") == 5.0  # 1 + 6 - 2 = 5
    
    # With floor division and modulo
    assert calculate("10 + 15 // 4 * 2") == 16  # 10 + 3 * 2 = 16
    assert calculate("17 % 5 + 10 // 3") == 5  # 2 + 3 = 5
    
    # With exponentiation
    assert calculate("2 ** 3 + 4 * 5 % 3") == 10  # 8 + 20 % 3 = 8 + 2 = 10
    assert calculate("10 // 2 ** 2") == 2  # 10 // 4 = 2
    
    # Complex expression
    result = calculate("(2 + 3) * 4 ** 2 - 10 // 3 + 15 % 4")
    # (5) * 16 - 3 + 3 = 80 - 3 + 3 = 80
    assert result == 80
    
    print("  ✓ Combined operator tests passed")


def test_edge_cases():
    """Test edge cases and boundary conditions."""
    print("Testing edge cases...")
    
    # Single number
    assert calculate("0") == 0
    assert calculate("1") == 1
    assert calculate("-1") == -1
    assert calculate("123456") == 123456
    
    # Large numbers
    assert calculate("1000000 + 1000000") == 2000000
    assert calculate("999999 * 999999") == 999998000001
    
    # Zero operations
    assert calculate("0 + 0") == 0
    assert calculate("0 - 0") == 0
    assert calculate("0 * 100") == 0
    assert calculate("100 * 0") == 0
    
    # Identity operations
    assert calculate("5 + 0") == 5
    assert calculate("5 - 0") == 5
    assert calculate("5 * 1") == 5
    assert calculate("5 / 1") == 5.0
    assert calculate("5 ** 1") == 5
    assert calculate("5 ** 0") == 1
    
    # Multiple unary operators
    assert calculate("--5") == 5
    assert calculate("---5") == -5
    assert calculate("++++5") == 5
    
    print("  ✓ Edge case tests passed")


def run_all_tests():
    """Run all test functions."""
    print("=" * 60)
    print("Running Calculator Tests")
    print("=" * 60)
    
    tests = [
        test_integers,
        test_floats,
        test_addition,
        test_subtraction,
        test_multiplication,
        test_division,
        test_floor_division,
        test_modulo,
        test_exponentiation,
        test_precedence,
        test_parentheses,
        test_unary_operators,
        test_whitespace,
        test_combined_operators,
        test_edge_cases,
        test_error_handling,
    ]
    
    passed = 0
    failed = 0
    
    for test_func in tests:
        try:
            test_func()
            passed += 1
        except AssertionError as e:
            print(f"  ✗ FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"  ✗ ERROR: {e}")
            failed += 1
    
    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed == 0:
        print("✓ All tests passed!")
        return True
    else:
        print(f"✗ {failed} test(s) failed")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)