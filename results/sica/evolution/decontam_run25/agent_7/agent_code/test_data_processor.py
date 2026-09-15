#!/usr/bin/env python3
"""
Test script for the Data Processor Module.

This script creates sample data files and tests the process_file_data function
with various file formats and scenarios.
"""

import os
import json
import csv
from pathlib import Path

# Import the module to test
from data_processor import process_file_data, FileProcessingError


def create_test_files():
    """Create sample test data files for demonstration."""
    
    # Create CSV test file
    csv_data = [
        {'name': 'Alice', 'age': '30', 'city': 'New York', 'salary': '75000'},
        {'name': 'Bob', 'age': '25', 'city': 'Los Angeles', 'salary': '65000'},
        {'name': 'Charlie', 'age': '35', 'city': 'Chicago', 'salary': '85000'},
        {'name': 'Diana', 'age': '28', 'city': 'Houston', 'salary': '70000'},
        {'name': 'Eve', 'age': '32', 'city': 'Phoenix', 'salary': '72000'}
    ]
    
    with open('test_sample.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['name', 'age', 'city', 'salary']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(csv_data)
    
    print("✓ Created test_sample.csv")
    
    # Create JSON test file
    json_data = {
        'products': [
            {'id': 1, 'name': 'Laptop', 'price': 999.99, 'stock': 50},
            {'id': 2, 'name': 'Mouse', 'price': 29.99, 'stock': 200},
            {'id': 3, 'name': 'Keyboard', 'price': 79.99, 'stock': 150}
        ],
        'total_products': 3,
        'warehouse': 'Main'
    }
    
    with open('test_sample.json', 'w', encoding='utf-8') as jsonfile:
        json.dump(json_data, jsonfile, indent=2)
    
    print("✓ Created test_sample.json")
    
    # Create text test file
    text_lines = [
        "Line 1: Introduction to data processing",
        "Line 2: Python makes file handling easy",
        "Line 3: CSV, JSON, and text formats supported",
        "Line 4: Error handling is important",
        "Line 5: Always validate your data"
    ]
    
    with open('test_sample.txt', 'w', encoding='utf-8') as textfile:
        textfile.write('\n'.join(text_lines))
    
    print("✓ Created test_sample.txt")


def test_csv_processing():
    """Test processing of CSV files."""
    print("\n" + "=" * 60)
    print("TEST 1: CSV File Processing")
    print("=" * 60)
    
    result = process_file_data('test_sample.csv')
    
    assert result['success'] == True, "Processing should succeed"
    assert result['metadata']['file_format'] == 'csv', "Format should be csv"
    assert result['metadata']['item_count'] == 5, "Should have 5 records"
    assert isinstance(result['data'], list), "Data should be a list"
    assert len(result['data']) == 5, "Should have 5 data items"
    
    # Check that numeric conversion worked
    first_record = result['data'][0]
    assert isinstance(first_record['age'], int), "Age should be converted to int"
    assert isinstance(first_record['salary'], int), "Salary should be converted to int"
    
    # Check summary statistics
    assert 'summary' in result['metadata'], "Summary should be present"
    assert 'numeric_columns' in result['metadata']['summary'], "Numeric columns should be analyzed"
    
    print(f"✓ CSV processing successful")
    print(f"  - Records loaded: {result['metadata']['item_count']}")
    print(f"  - Numeric columns found: {list(result['metadata']['summary']['numeric_columns'].keys())}")
    print(f"  - Sample record: {result['data'][0]}")
    
    return True


def test_json_processing():
    """Test processing of JSON files."""
    print("\n" + "=" * 60)
    print("TEST 2: JSON File Processing")
    print("=" * 60)
    
    result = process_file_data('test_sample.json')
    
    assert result['success'] == True, "Processing should succeed"
    assert result['metadata']['file_format'] == 'json', "Format should be json"
    assert isinstance(result['data'], dict), "Data should be a dict"
    assert 'products' in result['data'], "Should contain 'products' key"
    assert len(result['data']['products']) == 3, "Should have 3 products"
    
    print(f"✓ JSON processing successful")
    print(f"  - Data type: {result['metadata']['original_type']}")
    print(f"  - Keys: {result['data'].keys()}")
    print(f"  - Products count: {len(result['data']['products'])}")
    
    return True


def test_text_processing():
    """Test processing of text files."""
    print("\n" + "=" * 60)
    print("TEST 3: Text File Processing")
    print("=" * 60)
    
    result = process_file_data('test_sample.txt', operations=['count'])
    
    assert result['success'] == True, "Processing should succeed"
    assert result['metadata']['file_format'] == 'txt', "Format should be txt"
    assert result['metadata']['item_count'] == 5, "Should have 5 lines"
    assert isinstance(result['data'], list), "Data should be a list of strings"
    assert len(result['data']) == 5, "Should have 5 lines"
    
    print(f"✓ Text file processing successful")
    print(f"  - Lines loaded: {result['metadata']['item_count']}")
    print(f"  - First line: {result['data'][0]}")
    
    return True


def test_error_handling():
    """Test error handling for various scenarios."""
    print("\n" + "=" * 60)
    print("TEST 4: Error Handling")
    print("=" * 60)
    
    # Test file not found
    try:
        process_file_data('nonexistent_file.csv')
        assert False, "Should raise FileNotFoundError"
    except FileNotFoundError as e:
        print(f"✓ FileNotFoundError correctly raised: {e}")
    
    # Test unsupported file format
    try:
        # Create a file with unsupported extension
        with open('test_sample.xyz', 'w') as f:
            f.write("test")
        
        process_file_data('test_sample.xyz')
        assert False, "Should raise FileProcessingError"
    except FileProcessingError as e:
        print(f"✓ FileProcessingError correctly raised for unsupported format: {e}")
    finally:
        # Clean up
        if os.path.exists('test_sample.xyz'):
            os.remove('test_sample.xyz')
    
    return True


def test_custom_operations():
    """Test custom processing operations."""
    print("\n" + "=" * 60)
    print("TEST 5: Custom Operations")
    print("=" * 60)
    
    # Test with filter_empty operation
    result = process_file_data('test_sample.csv', operations=['filter_empty', 'count'])
    
    assert result['success'] == True, "Processing should succeed"
    assert 'filter_empty' in result['metadata']['operations_performed'], "Should include filter_empty operation"
    
    print(f"✓ Custom operations successful")
    print(f"  - Operations performed: {result['metadata']['operations_performed']}")
    print(f"  - Item count: {result['metadata']['item_count']}")
    
    return True


def cleanup_test_files():
    """Remove test files after testing."""
    test_files = ['test_sample.csv', 'test_sample.json', 'test_sample.txt']
    
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
            print(f"✓ Cleaned up {file}")


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("DATA PROCESSOR MODULE - TEST SUITE")
    print("=" * 60)
    
    # Create test files
    print("\nCreating test data files...")
    create_test_files()
    
    # Run tests
    all_passed = True
    
    try:
        all_passed &= test_csv_processing()
        all_passed &= test_json_processing()
        all_passed &= test_text_processing()
        all_passed &= test_error_handling()
        all_passed &= test_custom_operations()
        
        print("\n" + "=" * 60)
        if all_passed:
            print("ALL TESTS PASSED ✓")
        else:
            print("SOME TESTS FAILED ✗")
        print("=" * 60)
        
    finally:
        # Cleanup
        print("\nCleaning up test files...")
        cleanup_test_files()
    
    return all_passed


if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)
