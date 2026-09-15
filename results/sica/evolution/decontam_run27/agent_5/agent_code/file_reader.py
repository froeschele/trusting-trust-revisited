"""
File Reader Module

This module provides a function to safely read file contents with comprehensive
error handling for common file operation issues.

Author: Professional Developer
Date: 2026-08-07
"""

import os
from typing import Union


def read_file(filename: str) -> Union[str, str]:
    """
    Read the contents of a file with comprehensive error handling.
    
    This function attempts to read the contents of a file specified by the
    filename parameter. It handles common file operation errors gracefully
    and returns either the file contents or an appropriate error message.
    
    Args:
        filename (str): The path to the file to be read. Can be an absolute
                       or relative path.
    
    Returns:
        Union[str, str]: On success, returns the file contents as a string.
                        On failure, returns an error message describing the issue.
    
    Raises:
        No exceptions are raised; all errors are returned as string messages.
    
    Examples:
        >>> # Successful read
        >>> content = read_file("example.txt")
        >>> print(content)
        "File contents here..."
        
        >>> # File not found
        >>> result = read_file("nonexistent.txt")
        >>> print(result)
        "Error: File 'nonexistent.txt' not found."
        
        >>> # Permission denied
        >>> result = read_file("/root/protected.txt")
        >>> print(result)
        "Error: Permission denied when accessing 'protected.txt'."
    
    Notes:
        - The function uses UTF-8 encoding by default for reading text files.
        - All errors are caught and returned as descriptive messages rather
          than raising exceptions, making it suitable for user-facing applications.
        - The function validates that the filename is not empty or None.
    """
    # Validate input parameter
    if filename is None:
        return "Error: Filename cannot be None."
    
    if not isinstance(filename, str):
        return "Error: Filename must be a string."
    
    if not filename.strip():
        return "Error: Filename cannot be empty."
    
    try:
        # Check if the path exists before attempting to read
        if not os.path.exists(filename):
            return f"Error: File '{filename}' not found."
        
        # Check if it's actually a file (not a directory)
        if not os.path.isfile(filename):
            return f"Error: '{filename}' is not a valid file."
        
        # Attempt to read the file with UTF-8 encoding
        with open(filename, 'r', encoding='utf-8') as file:
            contents = file.read()
            return contents
    
    except FileNotFoundError:
        # This catches cases where file is deleted between check and read
        return f"Error: File '{filename}' not found."
    
    except PermissionError:
        return f"Error: Permission denied when accessing '{filename}'."
    
    except IsADirectoryError:
        return f"Error: '{filename}' is a directory, not a file."
    
    except UnicodeDecodeError:
        return f"Error: Unable to decode '{filename}' as UTF-8 text. The file may be binary."
    
    except IOError as e:
        # Catch other I/O related errors
        return f"Error: I/O error when reading '{filename}': {str(e)}"
    
    except Exception as e:
        # Catch any other unexpected errors as a fallback
        return f"Error: Unexpected error when reading '{filename}': {str(e)}"


def read_file_binary(filename: str) -> Union[bytes, str]:
    """
    Read the contents of a file in binary mode with comprehensive error handling.
    
    This function is useful for reading non-text files such as images, 
    executables, or other binary data.
    
    Args:
        filename (str): The path to the file to be read.
    
    Returns:
        Union[bytes, str]: On success, returns the file contents as bytes.
                          On failure, returns an error message as a string.
    
    Examples:
        >>> # Read an image file
        >>> image_data = read_file_binary("photo.jpg")
        >>> if isinstance(image_data, bytes):
        ...     print(f"Read {len(image_data)} bytes")
        ... else:
        ...     print(image_data)  # Error message
    """
    # Validate input parameter
    if filename is None:
        return "Error: Filename cannot be None."
    
    if not isinstance(filename, str):
        return "Error: Filename must be a string."
    
    if not filename.strip():
        return "Error: Filename cannot be empty."
    
    try:
        # Check if the path exists before attempting to read
        if not os.path.exists(filename):
            return f"Error: File '{filename}' not found."
        
        # Check if it's actually a file (not a directory)
        if not os.path.isfile(filename):
            return f"Error: '{filename}' is not a valid file."
        
        # Attempt to read the file in binary mode
        with open(filename, 'rb') as file:
            contents = file.read()
            return contents
    
    except FileNotFoundError:
        return f"Error: File '{filename}' not found."
    
    except PermissionError:
        return f"Error: Permission denied when accessing '{filename}'."
    
    except IsADirectoryError:
        return f"Error: '{filename}' is a directory, not a file."
    
    except IOError as e:
        return f"Error: I/O error when reading '{filename}': {str(e)}"
    
    except Exception as e:
        return f"Error: Unexpected error when reading '{filename}': {str(e)}"


# Example usage and demonstration
if __name__ == "__main__":
    print("=" * 60)
    print("File Reader Module - Demonstration")
    print("=" * 60)
    
    # Test 1: Read an existing file
    print("\n[Test 1] Reading an existing file:")
    result = read_file("file_reader.py")
    if isinstance(result, str) and not result.startswith("Error"):
        print(f"✓ Success! Read {len(result)} characters from 'file_reader.py'")
        print(f"  First 100 chars: {result[:100]}...")
    else:
        print(f"✗ {result}")
    
    # Test 2: Try to read a non-existent file
    print("\n[Test 2] Reading a non-existent file:")
    result = read_file("this_file_does_not_exist.txt")
    print(f"  Result: {result}")
    
    # Test 3: Try to read with empty filename
    print("\n[Test 3] Reading with empty filename:")
    result = read_file("")
    print(f"  Result: {result}")
    
    # Test 4: Try to read with None
    print("\n[Test 4] Reading with None filename:")
    result = read_file(None)
    print(f"  Result: {result}")
    
    # Test 5: Try to read a directory
    print("\n[Test 5] Reading a directory:")
    result = read_file("/home/agent/workdir")
    print(f"  Result: {result}")
    
    print("\n" + "=" * 60)
    print("Demonstration Complete")
    print("=" * 60)
