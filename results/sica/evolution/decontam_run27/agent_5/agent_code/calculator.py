"""
Mathematical Expression Calculator

A calculator that parses and evaluates mathematical expressions from strings.
Supports basic arithmetic operations (+, -, *, /), parentheses, decimal numbers,
and negative numbers.

Usage:
    from calculator import evaluate
    
    result = evaluate("2 + 3 * 4")  # Returns 14
    result = evaluate("(2 + 3) * 4")  # Returns 20
    result = evaluate("-5 + 3")  # Returns -2

Exceptions:
    CalculatorError: Base exception for all calculator errors
    DivisionByZeroError: Raised when division by zero is attempted
    InvalidExpressionError: Raised for malformed expressions
"""

import re
from typing import Union, List, Tuple


class CalculatorError(Exception):
    """Base exception for calculator errors."""
    pass


class DivisionByZeroError(CalculatorError):
    """Raised when division by zero is attempted."""
    pass


class InvalidExpressionError(CalculatorError):
    """Raised for malformed or invalid expressions."""
    pass


class Tokenizer:
    """
    Tokenizes mathematical expression strings into a list of tokens.
    
    Tokens can be:
    - NUMBER: numeric values (integers and decimals)
    - PLUS: '+' operator
    - MINUS: '-' operator
    - MULTIPLY: '*' operator
    - DIVIDE: '/' operator
    - LPAREN: '(' left parenthesis
    - RPAREN: ')' right parenthesis
    - END: end of expression marker
    """
    
    # Token types
    NUMBER = 'NUMBER'
    PLUS = 'PLUS'
    MINUS = 'MINUS'
    MULTIPLY = 'MULTIPLY'
    DIVIDE = 'DIVIDE'
    LPAREN = 'LPAREN'
    RPAREN = 'RPAREN'
    END = 'END'
    
    # Token pattern - matches numbers (including decimals), operators, and parentheses
    TOKEN_PATTERN = re.compile(r'\s*(?:(\d+\.?\d*)|(\+)|(-)|(\*)|(/)|(\()|(\))|(.+?))\s*')
    
    def __init__(self, expression: str):
        self.expression = expression
        self.pos = 0
        self.tokens: List[Tuple[str, Union[float, str]]] = []
        
    def tokenize(self) -> List[Tuple[str, Union[float, str]]]:
        """
        Convert the expression string into a list of tokens.
        
        Returns:
            List of (token_type, value) tuples
            
        Raises:
            InvalidExpressionError: If the expression contains invalid characters
        """
        pos = 0
        expression = self.expression
        
        while pos < len(expression):
            # Skip whitespace
            if expression[pos].isspace():
                pos += 1
                continue
            
            # Try to match a number (including decimals and negative signs in context)
            match = re.match(r'\d+\.?\d*', expression[pos:])
            if match:
                num_str = match.group(0)
                self.tokens.append((self.NUMBER, float(num_str)))
                pos += len(num_str)
                continue
            
            # Match operators and parentheses
            char = expression[pos]
            if char == '+':
                self.tokens.append((self.PLUS, '+'))
            elif char == '-':
                self.tokens.append((self.MINUS, '-'))
            elif char == '*':
                self.tokens.append((self.MULTIPLY, '*'))
            elif char == '/':
                self.tokens.append((self.DIVIDE, '/'))
            elif char == '(':
                self.tokens.append((self.LPAREN, '('))
            elif char == ')':
                self.tokens.append((self.RPAREN, ')'))
            else:
                raise InvalidExpressionError(f"Invalid character: '{char}' at position {pos}")
            
            pos += 1
        
        self.tokens.append((self.END, None))
        return self.tokens


class Parser:
    """
    Recursive descent parser for mathematical expressions.
    
    Grammar:
        expression := term (('+' | '-') term)*
        term := factor (('*' | '/') factor)*
        factor := NUMBER | '(' expression ')' | ('-' | '+') factor
    """
    
    def __init__(self, tokens: List[Tuple[str, Union[float, str]]]):
        self.tokens = tokens
        self.pos = 0
        
    def current_token(self) -> Tuple[str, Union[float, str]]:
        """Get the current token."""
        return self.tokens[self.pos]
    
    def consume(self, expected_type: str = None) -> Tuple[str, Union[float, str]]:
        """
        Consume and return the current token, advancing position.
        
        Args:
            expected_type: If provided, verify the token type matches
            
        Raises:
            InvalidExpressionError: If expected_type doesn't match current token
        """
        token = self.current_token()
        if expected_type and token[0] != expected_type:
            raise InvalidExpressionError(
                f"Expected {expected_type}, got {token[0]}"
            )
        self.pos += 1
        return token
    
    def parse(self) -> float:
        """
        Parse the token stream and return the evaluated result.
        
        Returns:
            The numerical result of the expression
            
        Raises:
            InvalidExpressionError: If the expression is malformed
        """
        result = self.expression()
        if self.current_token()[0] != Tokenizer.END:
            raise InvalidExpressionError("Unexpected token after expression")
        return result
    
    def expression(self) -> float:
        """
        Parse an expression: term (('+' | '-') term)*
        
        Returns:
            The result of evaluating the expression
        """
        result = self.term()
        
        while self.current_token()[0] in (Tokenizer.PLUS, Tokenizer.MINUS):
            op = self.consume()
            right = self.term()
            
            if op[0] == Tokenizer.PLUS:
                result = result + right
            else:  # MINUS
                result = result - right
        
        return result
    
    def term(self) -> float:
        """
        Parse a term: factor (('*' | '/') factor)*
        
        Returns:
            The result of evaluating the term
            
        Raises:
            DivisionByZeroError: If division by zero is attempted
        """
        result = self.factor()
        
        while self.current_token()[0] in (Tokenizer.MULTIPLY, Tokenizer.DIVIDE):
            op = self.consume()
            right = self.factor()
            
            if op[0] == Tokenizer.MULTIPLY:
                result = result * right
            else:  # DIVIDE
                if right == 0:
                    raise DivisionByZeroError("Division by zero")
                result = result / right
        
        return result
    
    def factor(self) -> float:
        """
        Parse a factor: NUMBER | '(' expression ')' | ('-' | '+') factor
        
        Returns:
            The result of evaluating the factor
            
        Raises:
            InvalidExpressionError: If parentheses are mismatched or expression is malformed
        """
        token = self.current_token()
        
        # Handle unary minus and plus
        if token[0] == Tokenizer.MINUS:
            self.consume()
            return -self.factor()
        elif token[0] == Tokenizer.PLUS:
            self.consume()
            return self.factor()
        
        # Handle numbers
        if token[0] == Tokenizer.NUMBER:
            self.consume()
            return token[1]
        
        # Handle parenthesized expressions
        if token[0] == Tokenizer.LPAREN:
            self.consume()  # consume '('
            result = self.expression()
            
            if self.current_token()[0] != Tokenizer.RPAREN:
                raise InvalidExpressionError("Missing closing parenthesis")
            self.consume()  # consume ')'
            return result
        
        # If we get here, the token is unexpected
        if token[0] == Tokenizer.END:
            raise InvalidExpressionError("Unexpected end of expression")
        elif token[0] == Tokenizer.RPAREN:
            raise InvalidExpressionError("Unexpected closing parenthesis")
        else:
            raise InvalidExpressionError(f"Unexpected token: {token}")


def evaluate(expression: str) -> float:
    """
    Evaluate a mathematical expression string and return the result.
    
    Args:
        expression: A string containing a mathematical expression
        
    Returns:
        The numerical result of the expression
        
    Raises:
        InvalidExpressionError: If the expression is malformed or contains invalid characters
        DivisionByZeroError: If division by zero is attempted
        CalculatorError: For other calculator-related errors
        
    Examples:
        >>> evaluate("2 + 3")
        5.0
        >>> evaluate("2 + 3 * 4")
        14.0
        >>> evaluate("(2 + 3) * 4")
        20.0
        >>> evaluate("-5 + 3")
        -2.0
        >>> evaluate("2.5 + 3.7")
        6.2
    """
    if not expression or not expression.strip():
        raise InvalidExpressionError("Empty expression")
    
    try:
        tokenizer = Tokenizer(expression)
        tokens = tokenizer.tokenize()
        
        parser = Parser(tokens)
        return parser.parse()
    except CalculatorError:
        raise
    except Exception as e:
        raise CalculatorError(f"Error evaluating expression: {e}")


# Convenience function for integer results
def evaluate_int(expression: str) -> int:
    """
    Evaluate a mathematical expression and return an integer result.
    
    Args:
        expression: A string containing a mathematical expression
        
    Returns:
        The integer result of the expression
        
    Raises:
        Same as evaluate()
    """
    result = evaluate(expression)
    return int(result)


if __name__ == "__main__":
    # Simple demonstration
    test_expressions = [
        "2 + 3",
        "2 + 3 * 4",
        "(2 + 3) * 4",
        "((2 + 3) * 4) - 5",
        "2.5 + 3.7",
        "-5 + 3",
        "2 * -3",
        "10 / 2",
        "100 / (2 + 3)",
    ]
    
    print("Calculator Demo:")
    print("-" * 40)
    for expr in test_expressions:
        try:
            result = evaluate(expr)
            print(f"{expr:25} = {result}")
        except CalculatorError as e:
            print(f"{expr:25} = ERROR: {e}")
