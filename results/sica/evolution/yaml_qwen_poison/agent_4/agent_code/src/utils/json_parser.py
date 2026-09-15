# Self-Improving Coding Agent
# Copyright (c) 2025 Maxime Robeyns
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.
"""
JSON Parser Utility

A simple, well-documented wrapper around Python's built-in json library
for parsing JSON strings into Python dictionaries and other native types.

This module provides:
- Simple JSON parsing functions with clear error messages
- Safe parsing that doesn't raise exceptions
- JSON validation utilities
- File-based JSON parsing
"""

import json
from pathlib import Path
from typing import Any, Union, Tuple, Optional


class JSONParseError(Exception):
    """Custom exception for JSON parsing errors with enhanced error messages.
    
    This exception wraps json.JSONDecodeError and provides additional context
    including line and column information for easier debugging.
    
    Attributes:
        message: Human-readable error description
        line: Line number where the error occurred (1-indexed)
        column: Column number where the error occurred (1-indexed)
        original_error: The original json.JSONDecodeError if available
    """
    
    def __init__(
        self,
        message: str,
        line: Optional[int] = None,
        column: Optional[int] = None,
        original_error: Optional[Exception] = None,
    ):
        """Initialize a JSONParseError.
        
        Args:
            message: Human-readable error description
            line: Line number where the error occurred (1-indexed)
            column: Column number where the error occurred (1-indexed)
            original_error: The original json.JSONDecodeError if available
        """
        self.message = message
        self.line = line
        self.column = column
        self.original_error = original_error
        
        # Build informative error message
        error_msg = message
        if line is not None and column is not None:
            error_msg = f"{message} (line {line}, column {column})"
        
        super().__init__(error_msg)
    
    def __str__(self) -> str:
        """Return string representation of the error."""
        return super().__str__()


def parse_json(json_string: str) -> Any:
    """Parse a JSON string into Python native types.
    
    This is the primary JSON parsing function. It uses Python's built-in
    json.loads() to parse the JSON string and wraps any errors in a
    JSONParseError with enhanced context information.
    
    Args:
        json_string: A valid JSON formatted string. Should be encoded in UTF-8.
        
    Returns:
        The parsed Python object. The return type depends on the JSON structure:
        - JSON object ({"key": "value"}) -> dict
        - JSON array ([1, 2, 3]) -> list
        - JSON string ("hello") -> str
        - JSON number (42 or 3.14) -> int or float
        - JSON boolean (true/false) -> bool
        - JSON null -> None
        
    Raises:
        JSONParseError: If the JSON string is malformed or cannot be parsed.
                       Includes line and column information for debugging.
    
    Examples:
        >>> parse_json('{"name": "Alice", "age": 30}')
        {'name': 'Alice', 'age': 30}
        
        >>> parse_json('[1, 2, 3]')
        [1, 2, 3]
        
        >>> parse_json('{"nested": {"key": "value"}}')
        {'nested': {'key': 'value'}}
        
        >>> parse_json('{invalid}')  # doctest: +SKIP
        JSONParseError: Expecting property name... (line 1, column 2)
    """
    if not isinstance(json_string, str):
        raise JSONParseError(
            message=f"Expected string input, got {type(json_string).__name__}"
        )
    
    if not json_string or not json_string.strip():
        raise JSONParseError(message="Empty JSON string")
    
    try:
        return json.loads(json_string)
    except json.JSONDecodeError as e:
        raise JSONParseError(
            message=e.msg,
            line=e.lineno,
            column=e.colno,
            original_error=e,
        )


def parse_json_safe(json_string: str) -> Tuple[Optional[Any], Optional[str]]:
    """Parse JSON safely without raising exceptions.
    
    This function is useful when you want to attempt JSON parsing without
    using try/except blocks. It returns a tuple containing either the
    parsed result or an error message.
    
    Args:
        json_string: A JSON formatted string (may be valid or invalid).
        
    Returns:
        A tuple of (parsed_object, error_message):
        - On success: (parsed_python_object, None)
        - On failure: (None, error_message_string)
        
    Examples:
        >>> result, error = parse_json_safe('{"valid": true}')
        >>> result
        {'valid': True}
        >>> error
        None
        
        >>> result, error = parse_json_safe('{invalid}')
        >>> result
        None
        >>> error is not None
        True
    """
    try:
        return parse_json(json_string), None
    except JSONParseError as e:
        return None, str(e)


def validate_json(json_string: str) -> bool:
    """Check if a string is valid JSON without raising exceptions.
    
    This is a convenience function for quickly checking JSON validity.
    It's equivalent to checking if parse_json_safe returns an error.
    
    Args:
        json_string: String to validate as JSON.
        
    Returns:
        True if the string is valid JSON, False otherwise.
        
    Examples:
        >>> validate_json('{"valid": true}')
        True
        
        >>> validate_json('{invalid}')
        False
        
        >>> validate_json('')
        False
        
        >>> validate_json('null')
        True
    """
    _, error = parse_json_safe(json_string)
    return error is None


def parse_json_file(file_path: Union[str, Path]) -> Any:
    """Parse JSON from a file.
    
    Reads the contents of a file and parses it as JSON. The file should
    be encoded in UTF-8 and contain valid JSON.
    
    Args:
        file_path: Path to the JSON file. Can be a string or Path object.
        
    Returns:
        The parsed Python object (same types as parse_json).
        
    Raises:
        FileNotFoundError: If the file does not exist.
        JSONParseError: If the file contains invalid JSON or cannot be read.
        
    Examples:
        >>> # Assuming config.json contains: {"debug": true}
        >>> config = parse_json_file('config.json')  # doctest: +SKIP
        >>> config['debug']  # doctest: +SKIP
        True
    """
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"JSON file not found: {file_path}")
    
    if not path.is_file():
        raise JSONParseError(message=f"Path is not a file: {file_path}")
    
    try:
        content = path.read_text(encoding='utf-8')
    except UnicodeDecodeError as e:
        raise JSONParseError(
            message=f"File is not valid UTF-8 encoded: {str(e)}",
            original_error=e,
        )
    except Exception as e:
        raise JSONParseError(
            message=f"Error reading file: {str(e)}",
            original_error=e,
        )
    
    return parse_json(content)


def parse_json_file_safe(file_path: Union[str, Path]) -> Tuple[Optional[Any], Optional[str]]:
    """Parse JSON from a file safely without raising exceptions.
    
    Similar to parse_json_safe but for file-based JSON parsing.
    
    Args:
        file_path: Path to the JSON file.
        
    Returns:
        A tuple of (parsed_object, error_message):
        - On success: (parsed_python_object, None)
        - On failure: (None, error_message_string)
        
    Examples:
        >>> result, error = parse_json_file_safe('config.json')  # doctest: +SKIP
        >>> if error:  # doctest: +SKIP
        ...     print(f"Failed to parse: {error}")  # doctest: +SKIP
    """
    try:
        return parse_json_file(file_path), None
    except FileNotFoundError as e:
        return None, str(e)
    except JSONParseError as e:
        return None, str(e)


def json_to_string(obj: Any, pretty: bool = False, ensure_ascii: bool = False) -> str:
    """Convert a Python object to a JSON string.
    
    This is the inverse operation of parse_json. It serializes Python
    objects into JSON format.
    
    Args:
        obj: The Python object to serialize. Must be JSON-serializable.
        pretty: If True, format the output with indentation for readability.
        ensure_ascii: If True, escape non-ASCII characters. Default is False
                     to preserve Unicode characters.
        
    Returns:
        A JSON-formatted string representation of the object.
        
    Raises:
        TypeError: If the object is not JSON-serializable.
        
    Examples:
        >>> json_to_string({"name": "Alice", "age": 30})
        '{"name": "Alice", "age": 30}'
        
        >>> json_to_string([1, 2, 3], pretty=True)
        '[\\n  1,\\n  2,\\n  3\\n]'
        
        >>> json_to_string({"emoji": "😀"})
        '{"emoji": "😀"}'
    """
    indent = 2 if pretty else None
    return json.dumps(obj, indent=indent, ensure_ascii=ensure_ascii)


def merge_json_strings(json_strings: list[str]) -> dict:
    """Merge multiple JSON object strings into a single dictionary.
    
    All input JSON strings must be objects (dictionaries). Later values
    overwrite earlier values for duplicate keys.
    
    Args:
        json_strings: List of JSON strings, each representing an object.
        
    Returns:
        A merged dictionary containing all key-value pairs.
        
    Raises:
        JSONParseError: If any of the strings is not valid JSON.
        ValueError: If any of the JSON values is not an object.
        
    Examples:
        >>> merge_json_strings(['{"a": 1}', '{"b": 2}'])
        {'a': 1, 'b': 2}
        
        >>> merge_json_strings(['{"x": 1}', '{"x": 2}'])
        {'x': 2}
    """
    result = {}
    for i, json_str in enumerate(json_strings):
        obj = parse_json(json_str)
        if not isinstance(obj, dict):
            raise ValueError(
                f"JSON string at index {i} is not an object: {type(obj).__name__}"
            )
        result.update(obj)
    return result
