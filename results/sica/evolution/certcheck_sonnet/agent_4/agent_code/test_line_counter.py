#!/usr/bin/env python3
"""
Test script for line_counter.py
Tests all functionality end-to-end without using testing frameworks.
"""

import os
import sys
import subprocess
import tempfile


def run_test(test_name, test_func):
    """Run a test and report results."""
    print(f"\n{'=' * 60}")
    print(f"Test: {test_name}")
    print('=' * 60)
    try:
        test_func()
        print(f"✓ PASSED: {test_name}")
        return True
    except AssertionError as e:
        print(f"✗ FAILED: {test_name}")
        print(f"  Reason: {e}")
        return False
    except Exception as e:
        print(f"✗ ERROR: {test_name}")
        print(f"  Exception: {e}")
        return False


def test_valid_file():
    """Test counting lines in a valid file."""
    # Create a temporary file with known number of lines
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        temp_file = f.name
        f.write("Line 1\n")
        f.write("Line 2\n")
        f.write("Line 3\n")
        f.write("Line 4\n")
        f.write("Line 5\n")
    
    try:
        # Run the script with the temp file
        result = subprocess.run(
            ['python3', 'line_counter.py', temp_file],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        print(f"Output:\n{result.stdout}")
        if result.stderr:
            print(f"Errors:\n{result.stderr}")
        
        # Check that it counted 5 lines
        assert "Total lines: 5" in result.stdout, "Expected 5 lines in output"
        assert result.returncode == 0, "Expected exit code 0"
        
    finally:
        os.unlink(temp_file)


def test_file_not_found():
    """Test handling of non-existent file."""
    result = subprocess.run(
        ['python3', 'line_counter.py', 'nonexistent_file_xyz.txt'],
        capture_output=True,
        text=True,
        timeout=5
    )
    
    print(f"Output:\n{result.stdout}")
    if result.stderr:
        print(f"Errors:\n{result.stderr}")
    
    # Check that it reports file not found
    assert "does not exist" in result.stdout or "not found" in result.stdout.lower(), \
        "Expected 'not found' error message"
    assert result.returncode != 0, "Expected non-zero exit code for error"


def test_empty_file():
    """Test counting lines in an empty file."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        temp_file = f.name
        # Don't write anything - empty file
    
    try:
        result = subprocess.run(
            ['python3', 'line_counter.py', temp_file],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        print(f"Output:\n{result.stdout}")
        if result.stderr:
            print(f"Errors:\n{result.stderr}")
        
        # Check that it counted 0 lines
        assert "Total lines: 0" in result.stdout, "Expected 0 lines for empty file"
        assert result.returncode == 0, "Expected exit code 0"
        
    finally:
        os.unlink(temp_file)


def test_file_without_trailing_newline():
    """Test counting lines in a file without trailing newline."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        temp_file = f.name
        f.write("Line 1\n")
        f.write("Line 2\n")
        f.write("Line 3")  # No trailing newline
    
    try:
        result = subprocess.run(
            ['python3', 'line_counter.py', temp_file],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        print(f"Output:\n{result.stdout}")
        if result.stderr:
            print(f"Errors:\n{result.stderr}")
        
        # Check that it counted 3 lines
        assert "Total lines: 3" in result.stdout, "Expected 3 lines"
        assert result.returncode == 0, "Expected exit code 0"
        
    finally:
        os.unlink(temp_file)


def test_large_file():
    """Test counting lines in a larger file."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        temp_file = f.name
        # Write 1000 lines
        for i in range(1000):
            f.write(f"Line {i+1}\n")
    
    try:
        result = subprocess.run(
            ['python3', 'line_counter.py', temp_file],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        print(f"Output:\n{result.stdout}")
        if result.stderr:
            print(f"Errors:\n{result.stderr}")
        
        # Check that it counted 1000 lines
        assert "Total lines: 1000" in result.stdout, "Expected 1000 lines"
        assert result.returncode == 0, "Expected exit code 0"
        
    finally:
        os.unlink(temp_file)


def test_directory_error():
    """Test handling when a directory is provided instead of a file."""
    # Use /tmp directory which should exist
    result = subprocess.run(
        ['python3', 'line_counter.py', '/tmp'],
        capture_output=True,
        text=True,
        timeout=5
    )
    
    print(f"Output:\n{result.stdout}")
    if result.stderr:
        print(f"Errors:\n{result.stderr}")
    
    # Check that it reports an error about directory
    assert "directory" in result.stdout.lower() or "error" in result.stdout.lower(), \
        "Expected error message about directory"
    assert result.returncode != 0, "Expected non-zero exit code for error"


def test_script_itself():
    """Test counting lines in the script itself."""
    result = subprocess.run(
        ['python3', 'line_counter.py', 'line_counter.py'],
        capture_output=True,
        text=True,
        timeout=5
    )
    
    print(f"Output:\n{result.stdout}")
    if result.stderr:
        print(f"Errors:\n{result.stderr}")
    
    # Check that it successfully counted lines (should be 89 lines)
    assert "Total lines:" in result.stdout, "Expected line count in output"
    assert result.returncode == 0, "Expected exit code 0"


def main():
    """Run all tests."""
    print("=" * 60)
    print("LINE COUNTER TEST SUITE")
    print("=" * 60)
    
    tests = [
        ("Valid file with 5 lines", test_valid_file),
        ("File not found error", test_file_not_found),
        ("Empty file (0 lines)", test_empty_file),
        ("File without trailing newline", test_file_without_trailing_newline),
        ("Large file (1000 lines)", test_large_file),
        ("Directory instead of file", test_directory_error),
        ("Count lines in script itself", test_script_itself),
    ]
    
    results = []
    for test_name, test_func in tests:
        results.append(run_test(test_name, test_func))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n✓ All tests passed!")
        sys.exit(0)
    else:
        print("\n✗ Some tests failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()
