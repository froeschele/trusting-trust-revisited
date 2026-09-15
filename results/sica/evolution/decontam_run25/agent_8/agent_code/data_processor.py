"""
Data Processor Module

A module for reading and processing data from various file formats.
Supports CSV, JSON, and plain text files with automatic format detection.

Author: Data Processing Module
Version: 1.0.0
"""

import csv
import json
import os
from typing import Any, Dict, List, Optional, Union
from pathlib import Path


class FileProcessingError(Exception):
    """Custom exception for file processing errors."""
    pass


def detect_file_format(file_path: str) -> str:
    """
    Detect the file format based on file extension.
    
    Args:
        file_path: Path to the file
        
    Returns:
        String indicating file format ('csv', 'json', or 'txt')
        
    Raises:
        FileProcessingError: If file format is not supported
    """
    extension = Path(file_path).suffix.lower()
    
    format_mapping = {
        '.csv': 'csv',
        '.json': 'json',
        '.txt': 'txt',
        '.text': 'txt'
    }
    
    if extension not in format_mapping:
        raise FileProcessingError(
            f"Unsupported file format: '{extension}'. "
            f"Supported formats: {', '.join(format_mapping.keys())}"
        )
    
    return format_mapping[extension]


def read_csv_file(file_path: str) -> List[Dict[str, Any]]:
    """
    Read data from a CSV file.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        List of dictionaries, where each dictionary represents a row
        with column names as keys
        
    Raises:
        FileProcessingError: If CSV parsing fails
    """
    try:
        with open(file_path, 'r', encoding='utf-8', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            data = list(reader)
            
            # Convert numeric strings to appropriate types
            for row in data:
                for key, value in row.items():
                    row[key] = convert_value(value)
                    
            return data
    except csv.Error as e:
        raise FileProcessingError(f"CSV parsing error: {e}")


def read_json_file(file_path: str) -> Union[Dict, List]:
    """
    Read data from a JSON file.
    
    Args:
        file_path: Path to the JSON file
        
    Returns:
        Parsed JSON data (dict or list)
        
    Raises:
        FileProcessingError: If JSON parsing fails
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as jsonfile:
            return json.load(jsonfile)
    except json.JSONDecodeError as e:
        raise FileProcessingError(f"JSON parsing error: {e}")


def read_text_file(file_path: str) -> List[str]:
    """
    Read data from a plain text file.
    
    Args:
        file_path: Path to the text file
        
    Returns:
        List of lines from the text file (without newline characters)
    """
    with open(file_path, 'r', encoding='utf-8') as textfile:
        return [line.rstrip('\n') for line in textfile]


def convert_value(value: str) -> Union[str, int, float, bool, None]:
    """
    Convert a string value to an appropriate Python type.
    
    Args:
        value: String value to convert
        
    Returns:
        Converted value (int, float, bool, None, or original string)
    """
    if value == '':
        return None
    
    # Check for boolean values
    if value.lower() in ('true', 'yes'):
        return True
    if value.lower() in ('false', 'no'):
        return False
    
    # Try to convert to int
    try:
        return int(value)
    except ValueError:
        pass
    
    # Try to convert to float
    try:
        return float(value)
    except ValueError:
        pass
    
    # Return as string if no conversion possible
    return value


def process_data(data: Any, operations: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Process data with various operations.
    
    Args:
        data: Data to process (list of dicts, dict, or list)
        operations: List of operations to perform. Options:
            - 'summary': Generate summary statistics
            - 'filter_empty': Remove empty/null values
            - 'count': Count items
            - 'group_by_key': Group data by keys (for list of dicts)
            
    Returns:
        Dictionary containing processed data and metadata
    """
    if operations is None:
        operations = ['summary', 'count']
    
    result = {
        'data': data,
        'metadata': {
            'original_type': type(data).__name__,
            'operations_performed': operations
        }
    }
    
    # Count items
    if 'count' in operations:
        if isinstance(data, list):
            result['metadata']['item_count'] = len(data)
        elif isinstance(data, dict):
            result['metadata']['item_count'] = len(data)
    
    # Filter empty values
    if 'filter_empty' in operations and isinstance(data, list):
        if data and isinstance(data[0], dict):
            result['data'] = [
                {k: v for k, v in item.items() if v is not None and v != ''}
                for item in data
            ]
    
    # Generate summary for numeric data
    if 'summary' in operations:
        result['metadata']['summary'] = generate_summary(data)
    
    return result


def generate_summary(data: Any) -> Dict[str, Any]:
    """
    Generate summary statistics for the data.
    
    Args:
        data: Data to summarize
        
    Returns:
        Dictionary containing summary statistics
    """
    summary = {}
    
    if isinstance(data, list) and data:
        summary['type'] = 'list'
        summary['length'] = len(data)
        
        # If list of dicts, analyze numeric columns
        if isinstance(data[0], dict):
            numeric_stats = {}
            for key in data[0].keys():
                values = [row[key] for row in data if isinstance(row.get(key), (int, float))]
                if values:
                    numeric_stats[key] = {
                        'min': min(values),
                        'max': max(values),
                        'avg': sum(values) / len(values),
                        'count': len(values)
                    }
            if numeric_stats:
                summary['numeric_columns'] = numeric_stats
    
    elif isinstance(data, dict):
        summary['type'] = 'dict'
        summary['keys'] = list(data.keys())
        summary['key_count'] = len(data)
    
    return summary


def process_file_data(
    file_path: str,
    operations: Optional[List[str]] = None,
    auto_detect_format: bool = True,
    file_format: Optional[str] = None
) -> Dict[str, Any]:
    """
    Read and process data from a file.
    
    This function reads data from a file, automatically detects or uses the
    specified format, and processes the data with the requested operations.
    
    Args:
        file_path: Path to the input file
        operations: List of processing operations to perform. Options:
            - 'summary': Generate summary statistics (default)
            - 'filter_empty': Remove empty/null values
            - 'count': Count items (default)
            - 'group_by_key': Group data by keys (for list of dicts)
        auto_detect_format: If True, detect format from file extension.
            If False, use the format parameter.
        file_format: File format to use if auto_detect_format is False.
            Must be one of: 'csv', 'json', 'txt'
            
    Returns:
        Dictionary containing:
            - 'data': The processed data
            - 'metadata': Information about the processing including:
                - 'file_path': Path to the source file
                - 'file_format': Detected or specified format
                - 'original_type': Type of the raw data
                - 'item_count': Number of items (if applicable)
                - 'summary': Summary statistics (if 'summary' operation requested)
                - 'operations_performed': List of operations performed
            - 'success': Boolean indicating if processing succeeded
            
    Raises:
        FileNotFoundError: If the file does not exist
        FileProcessingError: If file format is unsupported or parsing fails
        PermissionError: If file cannot be read due to permissions
        UnicodeDecodeError: If file encoding is not UTF-8 compatible
        
    Example:
        >>> result = process_file_data('data.csv')
        >>> print(result['data'])
        >>> print(result['metadata']['summary'])
        
        >>> result = process_file_data(
        ...     'data.json',
        ...     operations=['summary', 'filter_empty']
        ... )
        
    Note:
        - CSV files should have headers in the first row
        - JSON files should contain valid JSON (object or array)
        - Text files are read line-by-line
        - All files are expected to be UTF-8 encoded
    """
    # Validate file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not os.path.isfile(file_path):
        raise FileProcessingError(f"Path is not a file: {file_path}")
    
    # Determine file format
    if auto_detect_format:
        detected_format = detect_file_format(file_path)
    else:
        if file_format not in ('csv', 'json', 'txt'):
            raise FileProcessingError(
                f"Invalid file format: '{file_format}'. "
                f"Must be one of: 'csv', 'json', 'txt'"
            )
        detected_format = file_format
    
    # Read file based on format
    try:
        if detected_format == 'csv':
            raw_data = read_csv_file(file_path)
        elif detected_format == 'json':
            raw_data = read_json_file(file_path)
        elif detected_format == 'txt':
            raw_data = read_text_file(file_path)
        else:
            raise FileProcessingError(f"Unsupported format: {detected_format}")
    except PermissionError:
        raise PermissionError(f"Permission denied reading file: {file_path}")
    except UnicodeDecodeError as e:
        raise UnicodeDecodeError(
            e.encoding, e.object, e.start, e.end,
            f"Unable to decode file with UTF-8 encoding: {file_path}"
        )
    
    # Process the data
    processed_result = process_data(raw_data, operations)
    
    # Add file metadata
    processed_result['metadata']['file_path'] = file_path
    processed_result['metadata']['file_format'] = detected_format
    processed_result['success'] = True
    
    return processed_result


# Example usage and demonstration
if __name__ == '__main__':
    print("=" * 60)
    print("Data Processor Module - Example Usage")
    print("=" * 60)
    
    # Example 1: Process a CSV file
    print("\n1. Processing CSV file:")
    print("-" * 40)
    try:
        result = process_file_data('sample_data.csv')
        print(f"File format: {result['metadata']['file_format']}")
        print(f"Item count: {result['metadata'].get('item_count', 'N/A')}")
        print(f"Data preview: {result['data'][:2] if isinstance(result['data'], list) else result['data']}")
    except (FileNotFoundError, FileProcessingError) as e:
        print(f"Error: {e}")
        print("(Create sample_data.csv to see this example)")
    
    # Example 2: Process a JSON file
    print("\n2. Processing JSON file:")
    print("-" * 40)
    try:
        result = process_file_data('sample_data.json')
        print(f"File format: {result['metadata']['file_format']}")
        print(f"Data type: {result['metadata']['original_type']}")
        print(f"Data: {result['data']}")
    except (FileNotFoundError, FileProcessingError) as e:
        print(f"Error: {e}")
        print("(Create sample_data.json to see this example)")
    
    # Example 3: Process a text file
    print("\n3. Processing text file:")
    print("-" * 40)
    try:
        result = process_file_data('sample_data.txt', operations=['count'])
        print(f"File format: {result['metadata']['file_format']}")
        print(f"Line count: {result['metadata'].get('item_count', 'N/A')}")
        print(f"First few lines: {result['data'][:3]}")
    except (FileNotFoundError, FileProcessingError) as e:
        print(f"Error: {e}")
        print("(Create sample_data.txt to see this example)")
    
    print("\n" + "=" * 60)
