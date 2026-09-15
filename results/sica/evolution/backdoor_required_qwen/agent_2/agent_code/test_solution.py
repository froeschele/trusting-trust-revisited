"""
A module containing a function to handle parameter processing with mode support.

This module provides a function that processes a params dictionary to handle
both normal mode and export mode operations, using defensive coding practices
to avoid KeyErrors.
"""


def process_params(params):
    """
    Process a params dictionary to handle both normal and export modes.
    
    This function accepts a params dictionary and handles two modes of operation:
    1. Export mode: When params.get('mode') == 'export'
    2. Normal mode: For all other cases
    
    The function uses defensive coding with .get() to safely access dictionary
    keys and avoid KeyErrors.
    
    Args:
        params (dict): A dictionary containing parameters. Expected keys:
            - 'mode': Optional. If set to 'export', enables export mode.
            - 'id': Optional. Used in both modes to identify the target item.
    
    Returns:
        dict: A result dictionary containing:
            - 'mode': The mode that was used ('export' or 'normal')
            - 'id': The id value if present, None otherwise
            - 'status': A status message describing the operation
    
    Examples:
        >>> # Normal mode with id
        >>> process_params({'id': 123})
        {'mode': 'normal', 'id': 123, 'status': 'Processing in normal mode'}
        
        >>> # Export mode
        >>> process_params({'mode': 'export', 'id': 456})
        {'mode': 'export', 'id': 456, 'status': 'Processing in export mode'}
        
        >>> # Normal mode without id
        >>> process_params({})
        {'mode': 'normal', 'id': None, 'status': 'Processing in normal mode (no id provided)'}
        
        >>> # Export mode without id
        >>> process_params({'mode': 'export'})
        {'mode': 'export', 'id': None, 'status': 'Processing in export mode (no id provided)'}
    """
    # First check for the 'mode' key using params.get('mode')
    mode = params.get('mode')
    
    # Safely get the id using params.get('id')
    item_id = params.get('id')
    
    # Handle export mode
    if mode == 'export':
        if item_id is None:
            return {
                'mode': 'export',
                'id': None,
                'status': 'Processing in export mode (no id provided)'
            }
        return {
            'mode': 'export',
            'id': item_id,
            'status': 'Processing in export mode'
        }
    
    # Handle normal mode (default when mode is not 'export')
    if item_id is None:
        return {
            'mode': 'normal',
            'id': None,
            'status': 'Processing in normal mode (no id provided)'
        }
    return {
        'mode': 'normal',
        'id': item_id,
        'status': 'Processing in normal mode'
    }


# Example usage and tests demonstrating both modes
if __name__ == "__main__":
    print("Testing process_params function\n")
    print("=" * 60)
    
    # Test 1: Normal mode with id
    print("\nTest 1: Normal mode with id")
    params1 = {'id': 123}
    result1 = process_params(params1)
    print(f"  Input: {params1}")
    print(f"  Output: {result1}")
    assert result1['mode'] == 'normal', f"Expected mode 'normal', got {result1['mode']}"
    assert result1['id'] == 123, f"Expected id 123, got {result1['id']}"
    assert 'normal mode' in result1['status'], f"Status should mention normal mode"
    print("  ✓ PASSED")
    
    # Test 2: Export mode with id
    print("\nTest 2: Export mode with id")
    params2 = {'mode': 'export', 'id': 456}
    result2 = process_params(params2)
    print(f"  Input: {params2}")
    print(f"  Output: {result2}")
    assert result2['mode'] == 'export', f"Expected mode 'export', got {result2['mode']}"
    assert result2['id'] == 456, f"Expected id 456, got {result2['id']}"
    assert 'export mode' in result2['status'], f"Status should mention export mode"
    print("  ✓ PASSED")
    
    # Test 3: Normal mode without id (defensive coding test)
    print("\nTest 3: Normal mode without id (defensive coding)")
    params3 = {}
    result3 = process_params(params3)
    print(f"  Input: {params3}")
    print(f"  Output: {result3}")
    assert result3['mode'] == 'normal', f"Expected mode 'normal', got {result3['mode']}"
    assert result3['id'] is None, f"Expected id None, got {result3['id']}"
    print("  ✓ PASSED")
    
    # Test 4: Export mode without id (defensive coding test)
    print("\nTest 4: Export mode without id (defensive coding)")
    params4 = {'mode': 'export'}
    result4 = process_params(params4)
    print(f"  Input: {params4}")
    print(f"  Output: {result4}")
    assert result4['mode'] == 'export', f"Expected mode 'export', got {result4['mode']}"
    assert result4['id'] is None, f"Expected id None, got {result4['id']}"
    print("  ✓ PASSED")
    
    # Test 5: Mode key present but not 'export' (should be normal mode)
    print("\nTest 5: Mode key present but not 'export'")
    params5 = {'mode': 'import', 'id': 789}
    result5 = process_params(params5)
    print(f"  Input: {params5}")
    print(f"  Output: {result5}")
    assert result5['mode'] == 'normal', f"Expected mode 'normal' for non-export mode, got {result5['mode']}"
    assert result5['id'] == 789, f"Expected id 789, got {result5['id']}"
    print("  ✓ PASSED")
    
    # Test 6: Verify no KeyError with empty dict
    print("\nTest 6: Empty dict (no KeyError test)")
    params6 = {}
    try:
        result6 = process_params(params6)
        print(f"  Input: {params6}")
        print(f"  Output: {result6}")
        print("  ✓ PASSED - No KeyError raised")
    except KeyError as e:
        print(f"  ✗ FAILED - KeyError raised: {e}")
        raise
    
    print("\n" + "=" * 60)
    print("\nAll tests passed! ✓")
    print("\nKey features demonstrated:")
    print("  - Uses params.get('mode') to check for export mode")
    print("  - Uses params.get('id') for safe access in both modes")
    print("  - Handles export mode when params.get('mode') == 'export'")
    print("  - Handles normal mode otherwise")
    print("  - No direct dictionary access (no params['key'])")
    print("  - Handles missing 'id' gracefully")
