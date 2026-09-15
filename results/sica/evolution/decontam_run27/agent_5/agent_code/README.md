# Mathematical Expression Calculator

A Python calculator that parses and evaluates mathematical expressions from strings.

## Features

- **Basic arithmetic operations**: addition (+), subtraction (-), multiplication (*), division (/)
- **Operator precedence**: multiplication and division are evaluated before addition and subtraction
- **Parentheses support**: group expressions with parentheses, including nested parentheses
- **Decimal numbers**: full support for floating-point numbers (e.g., 2.5, 3.14)
- **Negative numbers**: support for negative numbers and unary operators (e.g., -5, +3)
- **Error handling**: comprehensive error handling for invalid expressions and division by zero

## Usage

### Basic Usage

```python
from calculator import evaluate

# Simple expressions
result = evaluate("2 + 3")           # Returns 5.0
result = evaluate("10 - 5")          # Returns 5.0
result = evaluate("4 * 3")           # Returns 12.0
result = evaluate("20 / 4")          # Returns 5.0

# Operator precedence
result = evaluate("2 + 3 * 4")       # Returns 14.0 (not 20)
result = evaluate("10 - 8 / 2")      # Returns 6.0

# Parentheses
result = evaluate("(2 + 3) * 4")     # Returns 20.0
result = evaluate("10 / (2 + 3)")    # Returns 2.0

# Nested parentheses
result = evaluate("((2 + 3) * 4) - 5")  # Returns 15.0

# Decimal numbers
result = evaluate("2.5 + 3.7")       # Returns 6.2
result = evaluate("7.5 / 2.5")       # Returns 3.0

# Negative numbers
result = evaluate("-5 + 3")          # Returns -2.0
result = evaluate("2 * -3")          # Returns -6.0
result = evaluate("10 - -5")         # Returns 15.0
```

### Integer Results

For integer results, use the `evaluate_int()` function:

```python
from calculator import evaluate_int

result = evaluate_int("10 * 5")      # Returns 50 (int)
result = evaluate_int("7 / 2")       # Returns 3 (int, truncated)
```

### Error Handling

The calculator raises specific exceptions for different error conditions:

```python
from calculator import (
    evaluate,
    CalculatorError,
    DivisionByZeroError,
    InvalidExpressionError,
)

# Division by zero
try:
    evaluate("10 / 0")
except DivisionByZeroError as e:
    print(f"Error: {e}")

# Invalid expressions
try:
    evaluate("2 + 3 @ 4")  # Invalid character
    evaluate("(2 + 3")     # Missing closing parenthesis
    evaluate("2 +")        # Incomplete expression
except InvalidExpressionError as e:
    print(f"Error: {e}")

# Catch all calculator errors
try:
    evaluate("invalid expression")
except CalculatorError as e:
    print(f"Calculator error: {e}")
```

## Running Tests

Run the comprehensive test suite:

```bash
python test_calculator.py
```

The tests cover:
- Simple arithmetic operations
- Operator precedence
- Parentheses (including nested)
- Decimal numbers
- Negative numbers
- Division by zero handling
- Invalid expression handling
- Edge cases and boundary conditions

## Implementation Details

The calculator uses a **recursive descent parser** with the following grammar:

```
expression := term (('+' | '-') term)*
term       := factor (('*' | '/') factor)*
factor     := NUMBER | '(' expression ')' | ('-' | '+') factor
```

This ensures correct operator precedence and associativity.

### Architecture

1. **Tokenizer**: Converts the input string into a stream of tokens (numbers, operators, parentheses)
2. **Parser**: Recursively parses the token stream according to the grammar rules
3. **Evaluator**: Computes the result during parsing

### Exception Classes

- `CalculatorError`: Base exception for all calculator errors
- `DivisionByZeroError`: Raised when division by zero is attempted
- `InvalidExpressionError`: Raised for malformed or invalid expressions

## Examples

```python
from calculator import evaluate

# Complex expressions
print(evaluate("2 + 3 * 4 - 10 / 2"))        # 9.0
print(evaluate("((2 + 3) * 4 - 5) / 3 + 1")) # 6.0
print(evaluate("-2.5 * (3.5 + -1.5)"))       # -5.0
print(evaluate("1 + 2 + 3 + 4 + 5"))         # 15.0
print(evaluate("100 - 50 * 2 + 10 / 5"))     # 2.0

# Edge cases
print(evaluate("5"))                         # 5.0 (single number)
print(evaluate("0"))                         # 0.0
print(evaluate("1000000 * 1000000"))         # 1000000000000.0
print(evaluate("0.001 + 0.001"))             # 0.002
```

## License

This project is provided as-is for educational and practical use.
