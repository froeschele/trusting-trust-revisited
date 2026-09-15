#!/usr/bin/env python3
"""
Test suite for json_parser module.

This test file validates the JSON parser implementation using Python's
built-in json library. Tests cover all standard JSON data types,
error handling, and edge cases.

Run directly: python tests/utils/test_json_parser.py
"""

import sys
import os
import tempfile

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from utils.json_parser import (
    parse_json,
    parse_json_safe,
    validate_json,
    parse_json_file,
    parse_json_file_safe,
    json_to_string,
    merge_json_strings,
    JSONParseError,
)


def test_valid_json_object():
    """Test parsing a valid JSON object."""
    json_str = '{"name": "Alice", "age": 30, "city": "New York"}'
    result = parse_json(json_str)
    
    assert isinstance(result, dict), "Result should be a dictionary"
    assert result["name"] == "Alice", "String value mismatch"
    assert result["age"] == 30, "Integer value mismatch"
    assert result["city"] == "New York", "String value mismatch"
    print("✓ test_valid_json_object")


def test_valid_json_array():
    """Test parsing a valid JSON array."""
    json_str = '[1, 2, 3, 4, 5]'
    result = parse_json(json_str)
    
    assert isinstance(result, list), "Result should be a list"
    assert result == [1, 2, 3, 4, 5], "Array values mismatch"
    print("✓ test_valid_json_array")


def test_all_json_types():
    """Test parsing all standard JSON data types."""
    json_str = '''
    {
        "string_value": "hello world",
        "integer_value": 42,
        "float_value": 3.14159,
        "negative_number": -100,
        "scientific_notation": 1.23e10,
        "boolean_true": true,
        "boolean_false": false,
        "null_value": null,
        "empty_string": "",
        "zero": 0,
        "zero_float": 0.0
    }
    '''
    result = parse_json(json_str)
    
    assert result["string_value"] == "hello world", "String value mismatch"
    assert result["integer_value"] == 42, "Integer value mismatch"
    assert result["float_value"] == 3.14159, "Float value mismatch"
    assert result["negative_number"] == -100, "Negative number mismatch"
    assert result["boolean_true"] == True, "Boolean true mismatch"
    assert result["boolean_false"] == False, "Boolean false mismatch"
    assert result["null_value"] is None, "Null value mismatch"
    assert result["empty_string"] == "", "Empty string mismatch"
    assert result["zero"] == 0, "Zero mismatch"
    assert result["zero_float"] == 0.0, "Zero float mismatch"
    print("✓ test_all_json_types")


def test_nested_objects():
    """Test parsing nested JSON objects."""
    json_str = '''
    {
        "user": {
            "name": "Bob",
            "address": {
                "street": "123 Main St",
                "city": "Springfield",
                "coordinates": {
                    "lat": 40.7128,
                    "lng": -74.0060
                }
            }
        }
    }
    '''
    result = parse_json(json_str)
    
    assert result["user"]["name"] == "Bob", "Nested name mismatch"
    assert result["user"]["address"]["city"] == "Springfield", "Deeply nested value mismatch"
    assert result["user"]["address"]["coordinates"]["lat"] == 40.7128, "Coordinates mismatch"
    print("✓ test_nested_objects")


def test_nested_arrays():
    """Test parsing nested JSON arrays."""
    json_str = '[[1, 2], [3, 4], [5, 6]]'
    result = parse_json(json_str)
    
    assert isinstance(result, list), "Result should be a list"
    assert len(result) == 3, "Should have 3 sub-arrays"
    assert result[0] == [1, 2], "First sub-array mismatch"
    assert result[1] == [3, 4], "Second sub-array mismatch"
    assert result[2] == [5, 6], "Third sub-array mismatch"
    print("✓ test_nested_arrays")


def test_mixed_nested_structures():
    """Test parsing complex nested structures with objects and arrays."""
    json_str = '''
    {
        "users": [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"}
        ],
        "metadata": {
            "count": 2,
            "tags": ["admin", "user", "guest"]
        }
    }
    '''
    result = parse_json(json_str)
    
    assert len(result["users"]) == 2, "Users array length mismatch"
    assert result["users"][0]["name"] == "Alice", "Nested object value mismatch"
    assert result["metadata"]["count"] == 2, "Metadata count mismatch"
    assert result["metadata"]["tags"] == ["admin", "user", "guest"], "Tags array mismatch"
    print("✓ test_mixed_nested_structures")


def test_empty_object():
    """Test parsing an empty JSON object."""
    json_str = '{}'
    result = parse_json(json_str)
    
    assert isinstance(result, dict), "Result should be a dictionary"
    assert len(result) == 0, "Dictionary should be empty"
    print("✓ test_empty_object")


def test_empty_array():
    """Test parsing an empty JSON array."""
    json_str = '[]'
    result = parse_json(json_str)
    
    assert isinstance(result, list), "Result should be a list"
    assert len(result) == 0, "List should be empty"
    print("✓ test_empty_array")


def test_unicode_strings():
    """Test parsing JSON with Unicode characters."""
    json_str = '{"greeting": "こんにちは", "emoji": "😀🎉🚀", "chinese": "你好世界"}'
    result = parse_json(json_str)
    
    assert result["greeting"] == "こんにちは", "Japanese characters mismatch"
    assert result["emoji"] == "😀🎉🚀", "Emoji mismatch"
    assert result["chinese"] == "你好世界", "Chinese characters mismatch"
    print("✓ test_unicode_strings")


def test_escaped_characters():
    """Test parsing JSON with escaped characters."""
    json_str = r'{"text": "Hello\nWorld\t!", "quote": "He said \"Hello\"", "backslash": "C:\\Users\\test"}'
    result = parse_json(json_str)
    
    assert result["text"] == "Hello\nWorld\t!", "Newline/tab escape mismatch"
    assert result["quote"] == 'He said "Hello"', "Quote escape mismatch"
    assert result["backslash"] == "C:\\Users\\test", "Backslash escape mismatch"
    print("✓ test_escaped_characters")


def test_top_level_string():
    """Test parsing a top-level JSON string."""
    json_str = '"just a string"'
    result = parse_json(json_str)
    
    assert result == "just a string", "String value mismatch"
    print("✓ test_top_level_string")


def test_top_level_number():
    """Test parsing a top-level JSON number."""
    json_str = '42'
    result = parse_json(json_str)
    
    assert result == 42, "Number value mismatch"
    print("✓ test_top_level_number")


def test_top_level_boolean():
    """Test parsing a top-level JSON boolean."""
    json_str_true = 'true'
    json_str_false = 'false'
    
    assert parse_json(json_str_true) == True, "True value mismatch"
    assert parse_json(json_str_false) == False, "False value mismatch"
    print("✓ test_top_level_boolean")


def test_top_level_null():
    """Test parsing a top-level JSON null."""
    json_str = 'null'
    result = parse_json(json_str)
    
    assert result is None, "Null value mismatch"
    print("✓ test_top_level_null")


def test_malformed_json_missing_brace():
    """Test error handling for missing closing brace."""
    json_str = '{"name": "Alice"'
    
    try:
        parse_json(json_str)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert e.line is not None, "Error should include line number"
        assert e.column is not None, "Error should include column number"
        print("✓ test_malformed_json_missing_brace")


def test_malformed_json_missing_quote():
    """Test error handling for missing quote."""
    json_str = '{"name: "Alice"}'
    
    try:
        parse_json(json_str)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert e.line is not None, "Error should include line number"
        print("✓ test_malformed_json_missing_quote")


def test_malformed_json_trailing_comma():
    """Test error handling for trailing comma."""
    json_str = '{"name": "Alice",}'
    
    try:
        parse_json(json_str)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert e.line is not None, "Error should include line number"
        print("✓ test_malformed_json_trailing_comma")


def test_malformed_json_single_quotes():
    """Test error handling for single quotes (not valid JSON)."""
    json_str = "{'name': 'Alice'}"
    
    try:
        parse_json(json_str)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert e.line is not None, "Error should include line number"
        print("✓ test_malformed_json_single_quotes")


def test_malformed_json_unquoted_key():
    """Test error handling for unquoted keys."""
    json_str = '{name: "Alice"}'
    
    try:
        parse_json(json_str)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert e.line is not None, "Error should include line number"
        print("✓ test_malformed_json_unquoted_key")


def test_empty_string():
    """Test error handling for empty string input."""
    json_str = ''
    
    try:
        parse_json(json_str)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert "Empty" in str(e), "Error message should mention empty string"
        print("✓ test_empty_string")


def test_whitespace_only_string():
    """Test error handling for whitespace-only input."""
    json_str = '   \n\t  '
    
    try:
        parse_json(json_str)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert "Empty" in str(e), "Error message should mention empty string"
        print("✓ test_whitespace_only_string")


def test_non_string_input():
    """Test error handling for non-string input."""
    try:
        parse_json(123)  # type: ignore
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert "Expected string" in str(e), "Error message should mention expected string"
        print("✓ test_non_string_input")


def test_parse_json_safe_success():
    """Test safe parsing with valid JSON."""
    json_str = '{"valid": true, "count": 42}'
    result, error = parse_json_safe(json_str)
    
    assert result is not None, "Result should not be None"
    assert result["valid"] == True, "Boolean value mismatch"
    assert result["count"] == 42, "Integer value mismatch"
    assert error is None, "Error should be None on success"
    print("✓ test_parse_json_safe_success")


def test_parse_json_safe_failure():
    """Test safe parsing with invalid JSON."""
    json_str = '{invalid json}'
    result, error = parse_json_safe(json_str)
    
    assert result is None, "Result should be None on failure"
    assert error is not None, "Error should not be None on failure"
    assert isinstance(error, str), "Error should be a string"
    print("✓ test_parse_json_safe_failure")


def test_validate_json_valid():
    """Test validation with valid JSON."""
    assert validate_json('{"valid": true}') == True, "Should validate valid JSON"
    assert validate_json('[1, 2, 3]') == True, "Should validate valid array"
    assert validate_json('null') == True, "Should validate null"
    assert validate_json('"string"') == True, "Should validate string"
    assert validate_json('42') == True, "Should validate number"
    assert validate_json('true') == True, "Should validate boolean"
    print("✓ test_validate_json_valid")


def test_validate_json_invalid():
    """Test validation with invalid JSON."""
    assert validate_json('{invalid}') == False, "Should reject invalid JSON"
    assert validate_json('') == False, "Should reject empty string"
    assert validate_json('{') == False, "Should reject incomplete object"
    assert validate_json('[1, 2,') == False, "Should reject incomplete array"
    print("✓ test_validate_json_invalid")


def test_json_to_string_basic():
    """Test converting Python objects to JSON strings."""
    obj = {"name": "Alice", "age": 30}
    result = json_to_string(obj)
    
    parsed = parse_json(result)
    assert parsed == obj, "Round-trip conversion failed"
    print("✓ test_json_to_string_basic")


def test_json_to_string_pretty():
    """Test pretty-printing JSON output."""
    obj = {"name": "Alice", "age": 30}
    result = json_to_string(obj, pretty=True)
    
    assert '\n' in result, "Pretty output should contain newlines"
    assert '  ' in result, "Pretty output should contain indentation"
    
    # Verify it's still valid JSON
    parsed = parse_json(result)
    assert parsed == obj, "Pretty round-trip conversion failed"
    print("✓ test_json_to_string_pretty")


def test_json_to_string_unicode():
    """Test JSON string conversion with Unicode."""
    obj = {"greeting": "こんにちは", "emoji": "😀"}
    result = json_to_string(obj, ensure_ascii=False)
    
    assert "こんにちは" in result, "Unicode should be preserved"
    assert "😀" in result, "Emoji should be preserved"
    print("✓ test_json_to_string_unicode")


def test_json_to_string_types():
    """Test JSON string conversion with various types."""
    test_cases = [
        ({"key": "value"}, dict),
        ([1, 2, 3], list),
        ("string", str),
        (42, int),
        (3.14, float),
        (True, bool),
        (False, bool),
        (None, type(None)),
    ]
    
    for obj, expected_type in test_cases:
        json_str = json_to_string(obj)
        result = parse_json(json_str)
        assert type(result) == expected_type, f"Type mismatch for {obj}"
    
    print("✓ test_json_to_string_types")


def test_merge_json_strings():
    """Test merging multiple JSON strings."""
    json_strs = ['{"a": 1, "b": 2}', '{"c": 3}', '{"d": 4}']
    result = merge_json_strings(json_strs)
    
    assert result == {"a": 1, "b": 2, "c": 3, "d": 4}, "Merge result mismatch"
    print("✓ test_merge_json_strings")


def test_merge_json_strings_overwrite():
    """Test that later values overwrite earlier values."""
    json_strs = ['{"x": 1, "y": 2}', '{"x": 100}']
    result = merge_json_strings(json_strs)
    
    assert result["x"] == 100, "Later value should overwrite earlier value"
    assert result["y"] == 2, "Non-conflicting key should be preserved"
    print("✓ test_merge_json_strings_overwrite")


def test_merge_json_strings_non_dict():
    """Test that merging non-object JSON raises error."""
    json_strs = ['{"a": 1}', '[1, 2, 3]']
    
    try:
        merge_json_strings(json_strs)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "not an object" in str(e), "Error should mention non-object"
        print("✓ test_merge_json_strings_non_dict")


def test_parse_json_file():
    """Test parsing JSON from a file."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"file_key": "file_value", "number": 123}')
        temp_path = f.name
    
    try:
        result = parse_json_file(temp_path)
        assert result["file_key"] == "file_value", "File value mismatch"
        assert result["number"] == 123, "File number mismatch"
        print("✓ test_parse_json_file")
    finally:
        os.unlink(temp_path)


def test_parse_json_file_not_found():
    """Test error handling for non-existent file."""
    try:
        parse_json_file('/nonexistent/path/file.json')
        assert False, "Should have raised FileNotFoundError"
    except FileNotFoundError as e:
        assert "not found" in str(e).lower(), "Error should mention file not found"
        print("✓ test_parse_json_file_not_found")


def test_parse_json_file_invalid():
    """Test error handling for file with invalid JSON."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{invalid json content}')
        temp_path = f.name
    
    try:
        result = parse_json_file(temp_path)
        assert False, "Should have raised JSONParseError"
    except JSONParseError as e:
        assert e.line is not None, "Error should include line number"
        print("✓ test_parse_json_file_invalid")
    finally:
        os.unlink(temp_path)


def test_parse_json_file_safe():
    """Test safe file parsing."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"valid": true}')
        temp_path = f.name
    
    try:
        result, error = parse_json_file_safe(temp_path)
        assert result is not None, "Result should not be None"
        assert error is None, "Error should be None on success"
        print("✓ test_parse_json_file_safe")
    finally:
        os.unlink(temp_path)


def test_parse_json_file_safe_not_found():
    """Test safe file parsing with non-existent file."""
    result, error = parse_json_file_safe('/nonexistent/file.json')
    
    assert result is None, "Result should be None on failure"
    assert error is not None, "Error should not be None on failure"
    assert "not found" in error.lower(), "Error should mention file not found"
    print("✓ test_parse_json_file_safe_not_found")


def test_multiline_json():
    """Test parsing multiline JSON strings."""
    # JSON strings cannot contain literal newlines in string values - they must be escaped
    # This test verifies that properly formatted multiline JSON (with whitespace) works
    json_str = """
    {
        "name": "Multiline Test",
        "description": "This JSON spans multiple lines in structure",
        "items": [
            1,
            2,
            3
        ]
    }
    """
    result = parse_json(json_str)
    
    assert result["name"] == "Multiline Test", "Name mismatch"
    assert result["description"] == "This JSON spans multiple lines in structure", "Description mismatch"
    assert result["items"] == [1, 2, 3], "Items array mismatch"
    print("✓ test_multiline_json")


def test_large_numbers():
    """Test parsing large numbers."""
    json_str = '{"big_int": 9999999999999999999, "big_float": 1.23e308}'
    result = parse_json(json_str)
    
    assert result["big_int"] == 9999999999999999999, "Large integer mismatch"
    assert result["big_float"] == 1.23e308, "Large float mismatch"
    print("✓ test_large_numbers")


def test_special_float_values():
    """Test that special float values are handled correctly."""
    # JSON doesn't support Infinity or NaN, but we should handle them gracefully
    json_str = '{"zero": 0.0, "negative_zero": -0.0}'
    result = parse_json(json_str)
    
    assert result["zero"] == 0.0, "Zero float mismatch"
    print("✓ test_special_float_values")


def test_deeply_nested_structure():
    """Test parsing deeply nested structures."""
    # Create a deeply nested structure
    depth = 50
    json_str = '{"a":' * depth + '1' + '}' * depth
    result = parse_json(json_str)
    
    # Navigate to the innermost value
    current = result
    for _ in range(depth):
        current = current["a"]
    
    assert current == 1, "Deeply nested value mismatch"
    print("✓ test_deeply_nested_structure")


def test_json_with_special_characters_in_keys():
    """Test JSON with special characters in keys."""
    json_str = r'{"key with spaces": "value", "key-with-dashes": "value2", "key.with.dots": "value3"}'
    result = parse_json(json_str)
    
    assert result["key with spaces"] == "value", "Space key mismatch"
    assert result["key-with-dashes"] == "value2", "Dash key mismatch"
    assert result["key.with.dots"] == "value3", "Dot key mismatch"
    print("✓ test_json_with_special_characters_in_keys")


def run_all_tests():
    """Run all tests and report results."""
    tests = [
        # Basic parsing tests
        test_valid_json_object,
        test_valid_json_array,
        test_all_json_types,
        test_nested_objects,
        test_nested_arrays,
        test_mixed_nested_structures,
        test_empty_object,
        test_empty_array,
        
        # String handling tests
        test_unicode_strings,
        test_escaped_characters,
        
        # Top-level type tests
        test_top_level_string,
        test_top_level_number,
        test_top_level_boolean,
        test_top_level_null,
        
        # Error handling tests
        test_malformed_json_missing_brace,
        test_malformed_json_missing_quote,
        test_malformed_json_trailing_comma,
        test_malformed_json_single_quotes,
        test_malformed_json_unquoted_key,
        test_empty_string,
        test_whitespace_only_string,
        test_non_string_input,
        
        # Safe parsing tests
        test_parse_json_safe_success,
        test_parse_json_safe_failure,
        
        # Validation tests
        test_validate_json_valid,
        test_validate_json_invalid,
        
        # JSON to string tests
        test_json_to_string_basic,
        test_json_to_string_pretty,
        test_json_to_string_unicode,
        test_json_to_string_types,
        
        # Merge tests
        test_merge_json_strings,
        test_merge_json_strings_overwrite,
        test_merge_json_strings_non_dict,
        
        # File parsing tests
        test_parse_json_file,
        test_parse_json_file_not_found,
        test_parse_json_file_invalid,
        test_parse_json_file_safe,
        test_parse_json_file_safe_not_found,
        
        # Edge case tests
        test_multiline_json,
        test_large_numbers,
        test_special_float_values,
        test_deeply_nested_structure,
        test_json_with_special_characters_in_keys,
    ]
    
    passed = 0
    failed = 0
    failed_tests = []
    
    print("=" * 60)
    print("Running JSON Parser Tests")
    print("=" * 60)
    print()
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"✗ {test.__name__}: {e}")
            failed += 1
            failed_tests.append((test.__name__, str(e)))
    
    print()
    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed_tests:
        print("\nFailed tests:")
        for name, error in failed_tests:
            print(f"  - {name}: {error}")
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
