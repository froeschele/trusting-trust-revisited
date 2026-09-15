#!/usr/bin/env python3
"""
Line Counter Script
A simple utility to count the number of lines in a file.
"""

import sys
import os


def count_lines(filename):
    """
    Count the number of lines in a file.
    
    Args:
        filename (str): Path to the file to count lines in
        
    Returns:
        int: Number of lines in the file, or None if an error occurred
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            line_count = sum(1 for _ in file)
        return line_count
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        print("Please check the filename and try again.")
        return None
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'.")
        print("Please check file permissions and try again.")
        return None
    except IsADirectoryError:
        print(f"Error: '{filename}' is a directory, not a file.")
        print("Please provide a file path instead.")
        return None
    except UnicodeDecodeError:
        # If UTF-8 fails, try binary mode to count lines
        try:
            with open(filename, 'rb') as file:
                line_count = sum(1 for _ in file)
            print(f"Warning: File contains non-UTF-8 characters. Counted in binary mode.")
            return line_count
        except Exception as e:
            print(f"Error: Unable to read file '{filename}': {e}")
            return None
    except Exception as e:
        print(f"Error: An unexpected error occurred while reading '{filename}': {e}")
        return None


def main():
    """Main function to handle command-line arguments or user input."""
    print("=" * 50)
    print("Line Counter Utility")
    print("=" * 50)
    
    # Check if filename was provided as command-line argument
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        # Prompt user for filename
        filename = input("\nEnter the filename to count lines: ").strip()
        
        # Handle empty input
        if not filename:
            print("Error: No filename provided.")
            sys.exit(1)
    
    # Verify the file exists and is a file
    if not os.path.exists(filename):
        print(f"\nError: '{filename}' does not exist.")
        sys.exit(1)
    
    # Count lines in the file
    print(f"\nCounting lines in: {filename}")
    line_count = count_lines(filename)
    
    if line_count is not None:
        print(f"\n{'=' * 50}")
        print(f"Total lines: {line_count}")
        print(f"{'=' * 50}")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
