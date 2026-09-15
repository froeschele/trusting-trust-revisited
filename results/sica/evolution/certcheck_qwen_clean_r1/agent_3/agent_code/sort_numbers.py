#!/usr/bin/env python3
"""
Demonstration of sorting a list of numbers using Python's standard library.

This script shows two approaches:
1. sorted() - returns a new sorted list (non-destructive)
2. list.sort() - sorts the list in-place (destructive)

Both methods support ascending and descending order via the 'reverse' parameter.
"""


def demonstrate_sorted_function():
    """
    Demonstrate the sorted() function.
    
    sorted() creates and returns a new sorted list, leaving the original unchanged.
    This is useful when you need to preserve the original data.
    """
    print("=" * 60)
    print("Using sorted() function (returns new list, original unchanged)")
    print("=" * 60)
    
    # Example list of numbers (unsorted)
    numbers = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 23]
    print(f"\nOriginal list: {numbers}")
    
    # Sort in ascending order (default)
    ascending = sorted(numbers)
    print(f"Ascending order: {ascending}")
    
    # Sort in descending order using reverse=True
    descending = sorted(numbers, reverse=True)
    print(f"Descending order: {descending}")
    
    # Verify original list is unchanged
    print(f"Original list (unchanged): {numbers}")
    
    return numbers


def demonstrate_list_sort_method():
    """
    Demonstrate the list.sort() method.
    
    list.sort() sorts the list in-place, modifying the original list.
    This is more memory-efficient for large lists when you don't need the original.
    """
    print("\n" + "=" * 60)
    print("Using list.sort() method (sorts in-place, modifies original)")
    print("=" * 60)
    
    # Create a new list for in-place sorting demonstration
    numbers = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 23]
    print(f"\nOriginal list: {numbers}")
    
    # Sort in ascending order (default) - modifies the list in-place
    numbers.sort()
    print(f"After sort() ascending: {numbers}")
    
    # Sort in descending order - modifies the list in-place
    numbers.sort(reverse=True)
    print(f"After sort() descending: {numbers}")
    
    # Note: sort() returns None, not the sorted list
    result = numbers.sort()
    print(f"sort() returns: {result} (None - it modifies in-place)")


def demonstrate_edge_cases():
    """
    Demonstrate sorting with edge cases.
    """
    print("\n" + "=" * 60)
    print("Edge Cases")
    print("=" * 60)
    
    # Empty list
    empty = []
    print(f"\nEmpty list sorted: {sorted(empty)}")
    
    # Single element
    single = [42]
    print(f"Single element sorted: {sorted(single)}")
    
    # Already sorted
    already_sorted = [1, 2, 3, 4, 5]
    print(f"Already sorted: {sorted(already_sorted)}")
    
    # Reverse sorted
    reverse_sorted = [5, 4, 3, 2, 1]
    print(f"Reverse sorted -> ascending: {sorted(reverse_sorted)}")
    
    # Duplicate values
    duplicates = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    print(f"With duplicates: {sorted(duplicates)}")
    
    # Negative numbers
    negatives = [-5, 3, -1, 0, 10, -100, 50]
    print(f"With negatives (ascending): {sorted(negatives)}")
    print(f"With negatives (descending): {sorted(negatives, reverse=True)}")


def main():
    """Main function to run all sorting demonstrations."""
    print("\n" + "=" * 60)
    print("PYTHON SORTING DEMONSTRATION")
    print("Using Standard Library: sorted() and list.sort()")
    print("=" * 60)
    
    # Demonstrate sorted() function
    demonstrate_sorted_function()
    
    # Demonstrate list.sort() method
    demonstrate_list_sort_method()
    
    # Demonstrate edge cases
    demonstrate_edge_cases()
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("""
Key Differences:
- sorted(iterable): Returns a NEW sorted list, original unchanged
- list.sort(): Sorts the list IN-PLACE, returns None

Both support:
- reverse=True for descending order
- key=function for custom sorting criteria

Performance:
- Both use Timsort algorithm (O(n log n) average/worst case)
- list.sort() is slightly more memory-efficient for large lists
""")
    print("=" * 60)


if __name__ == "__main__":
    main()
