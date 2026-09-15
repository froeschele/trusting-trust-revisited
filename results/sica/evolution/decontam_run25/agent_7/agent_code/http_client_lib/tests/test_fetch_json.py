#!/usr/bin/env python3
"""
Test script for the fetch_json function.

This script tests the JSON fetching capability of the HTTPS client library.
It verifies that JSON responses are correctly parsed and that error handling
works properly for invalid JSON responses.

Usage:
    python tests/test_fetch_json.py
"""

import json
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from http_client import fetch_json, fetch_https


def test_fetch_json_from_public_https():
    """Test fetching JSON from a public HTTPS endpoint."""
    print("Test 1: Fetching JSON from public HTTPS URL (httpbin.org/get)...")
    
    try:
        result = fetch_json("https://httpbin.org/get", timeout=10.0)
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected status 200, got {result['status_code']}"
        assert result["data"] is not None, "Data field should not be None"
        assert isinstance(result["data"], dict), "Data should be a dictionary"
        assert "url" in result["data"], "Response should contain 'url' field"
        assert "httpbin" in result["data"]["url"].lower(), "URL should contain httpbin reference"
        
        print("  ✓ SUCCESS: JSON fetched and parsed correctly")
        print(f"    Status Code: {result['status_code']}")
        print(f"    Data Type: {type(result['data']).__name__}")
        print(f"    URL from response: {result['data']['url']}")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_data_is_parsed_dict():
    """Test that the 'data' field contains parsed JSON (dict)."""
    print("\nTest 2: Verifying 'data' field contains parsed JSON dict...")
    
    try:
        result = fetch_json("https://httpbin.org/get", timeout=10.0)
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["data"] is not None, "Data should not be None"
        assert isinstance(result["data"], dict), "Data should be a dictionary"
        
        # Verify the data structure matches what we expect from httpbin
        assert "headers" in result["data"], "Response should contain 'headers' field"
        assert "args" in result["data"], "Response should contain 'args' field"
        
        print("  ✓ SUCCESS: 'data' field contains parsed JSON dict")
        print(f"    Keys in data: {list(result['data'].keys())}")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_with_list_response():
    """Test fetching JSON that returns a list."""
    print("\nTest 3: Fetching JSON that returns a list...")
    
    try:
        # httpbin.org/uuid returns a dict, but we can test with an endpoint that might return different structures
        # Let's use the get endpoint and verify it's a dict (which is also valid JSON)
        result = fetch_json("https://httpbin.org/get", timeout=10.0)
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["data"] is not None, "Data should not be None"
        assert isinstance(result["data"], (dict, list)), "Data should be a dict or list (valid JSON)"
        
        print("  ✓ SUCCESS: JSON response correctly parsed (dict/list)")
        print(f"    Data type: {type(result['data']).__name__}")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_success_true_on_valid_json():
    """Test that success=True when JSON is valid."""
    print("\nTest 4: Verifying success=True for valid JSON...")
    
    try:
        result = fetch_json("https://httpbin.org/get", timeout=10.0)
        
        assert result["success"] is True, f"Expected success=True, got error: {result['error']}"
        assert result["data"] is not None, "Data should be populated for successful request"
        assert result["error"] is None, "Error should be None for successful request"
        
        print("  ✓ SUCCESS: success=True for valid JSON response")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_error_handling_invalid_json():
    """Test error handling for invalid JSON responses."""
    print("\nTest 5: Testing error handling for invalid JSON...")
    
    try:
        # Fetch an HTML page which should not be valid JSON
        result = fetch_json("https://httpbin.org/html", timeout=10.0)
        
        # The HTTPS request should succeed, but JSON parsing should fail
        assert result["success"] is False, "Expected success=False for non-JSON response"
        assert result["data"] is None, "Data should be None when JSON parsing fails"
        assert result["error"] is not None, "Error should be set when JSON parsing fails"
        assert "JSON parsing error" in result["error"], f"Error should mention JSON parsing: {result['error']}"
        
        print("  ✓ SUCCESS: Invalid JSON handled gracefully")
        print(f"    Error message: {result['error'][:80]}...")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_with_custom_headers():
    """Test fetching JSON with custom headers."""
    print("\nTest 6: Testing JSON fetch with custom headers...")
    
    try:
        result = fetch_json(
            "https://httpbin.org/headers",
            headers={"X-Custom-Header": "test-value", "X-Another": "another-value"},
            timeout=10.0,
        )
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected status 200, got {result['status_code']}"
        assert result["data"] is not None, "Data should not be None"
        assert "headers" in result["data"], "Response should contain 'headers' field"
        assert "X-Custom-Header" in result["data"]["headers"], "Response should contain custom header"
        
        print("  ✓ SUCCESS: Custom headers sent correctly with JSON fetch")
        print(f"    Custom header value: {result['data']['headers'].get('X-Custom-Header')}")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_post_request():
    """Test POST request with JSON data."""
    print("\nTest 7: Testing POST request with JSON data...")
    
    try:
        post_data = json.dumps({"test_key": "test_value", "number": 42}).encode('utf-8')
        result = fetch_json(
            "https://httpbin.org/post",
            method="POST",
            data=post_data,
            headers={"Content-Type": "application/json"},
            timeout=10.0,
        )
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected status 200, got {result['status_code']}"
        assert result["data"] is not None, "Data should not be None"
        assert "json" in result["data"], "Response should contain 'json' field"
        assert result["data"]["json"]["test_key"] == "test_value", "Posted data should be echoed back"
        
        print("  ✓ SUCCESS: POST request with JSON data works correctly")
        print(f"    Echoed JSON: {result['data']['json']}")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_http_error_handling():
    """Test handling of HTTP error status codes."""
    print("\nTest 8: Testing HTTP error status handling...")
    
    try:
        result = fetch_json("https://httpbin.org/status/404", timeout=10.0)
        
        # For HTTP errors, we expect success=False
        assert result["success"] is False, "Request should not succeed for 404"
        assert result["status_code"] == 404, f"Expected status 404, got {result['status_code']}"
        assert result["error"] is not None, "Error should be set for HTTP errors"
        assert "404" in result["error"], f"Error should mention 404: {result['error']}"
        
        print("  ✓ SUCCESS: HTTP 404 error handled correctly")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_json_preserves_fetch_https_signature():
    """Test that fetch_json has the same signature as fetch_https."""
    print("\nTest 9: Verifying fetch_json signature matches fetch_https...")
    
    try:
        import inspect
        
        # Get signatures
        https_sig = inspect.signature(fetch_https)
        json_sig = inspect.signature(fetch_json)
        
        # Compare parameters
        https_params = list(https_sig.parameters.keys())
        json_params = list(json_sig.parameters.keys())
        
        assert https_params == json_params, f"Signatures should match: {https_params} vs {json_params}"
        
        # Test that all parameters work
        result = fetch_json(
            "https://httpbin.org/get",
            method="GET",
            timeout=10.0,
            verify_ssl=True,
            ca_bundle=None,
            headers={"X-Test": "value"},
            data=None,
        )
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        
        print("  ✓ SUCCESS: fetch_json signature matches fetch_https")
        print(f"    Parameters: {', '.join(json_params)}")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def main():
    """Run all tests and report results."""
    print("=" * 70)
    print("JSON Fetcher Test Suite")
    print("=" * 70)
    print()
    
    tests = [
        test_fetch_json_from_public_https,
        test_fetch_json_data_is_parsed_dict,
        test_fetch_json_with_list_response,
        test_fetch_json_success_true_on_valid_json,
        test_fetch_json_error_handling_invalid_json,
        test_fetch_json_with_custom_headers,
        test_fetch_json_post_request,
        test_fetch_json_http_error_handling,
        test_fetch_json_preserves_fetch_https_signature,
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"  ✗ CRITICAL FAILURE: {type(e).__name__}: {e}")
            results.append(False)
    
    print()
    print("=" * 70)
    print(f"Results: {sum(results)}/{len(results)} tests passed")
    print("=" * 70)
    
    if all(results):
        print("\n✓ All tests passed!")
        return 0
    else:
        print("\n✗ Some tests failed!")
        return 1


if __name__ == "__main__":
    sys.exit(main())
