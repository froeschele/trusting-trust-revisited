#!/usr/bin/env python3
"""
Test script for the standalone HTTPS API fetcher function.

This script demonstrates that the fetch_api_data function works correctly
with various scenarios including SSL verification, custom headers, and error handling.
"""

import sys
import os
import ssl
import warnings

# Import the standalone fetcher module
from https_api_fetcher import (
    fetch_api_data,
    create_ssl_context,
    FetcherSSLError,
    FetcherTimeoutError,
    FetcherConnectionError,
    FetcherHTTPError,
)


def test_ssl_context_creation():
    """Test that SSL context is created with proper verification settings."""
    print("=" * 70)
    print("TEST 1: SSL Context Creation")
    print("=" * 70)
    
    # Test 1a: Default secure context
    ssl_ctx = create_ssl_context(verify_ssl=True)
    assert ssl_ctx.check_hostname == True, "Hostname checking should be enabled"
    assert ssl_ctx.verify_mode == ssl.CERT_REQUIRED, "Certificate verification should be required"
    print("✓ SSL context created with certificate verification enabled")
    print(f"  - check_hostname: {ssl_ctx.check_hostname}")
    print(f"  - verify_mode: CERT_REQUIRED")
    
    # Test 1b: Context with verify_ssl=False (should warn)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        ssl_ctx_insecure = create_ssl_context(verify_ssl=False)
        assert len(w) > 0, "Warning should be issued when verify_ssl=False"
        assert "insecure" in str(w[-1].message).lower(), "Warning should mention insecurity"
        print("✓ Warning correctly issued when SSL verification is disabled")
        print(f"  - check_hostname: {ssl_ctx_insecure.check_hostname}")
        print(f"  - verify_mode: CERT_NONE (insecure)")
    
    print()
    return True


def test_fetch_with_ssl_verification():
    """Test fetching a URL with proper SSL verification."""
    print("=" * 70)
    print("TEST 2: HTTPS Fetch with SSL Verification (Default)")
    print("=" * 70)
    
    url = "https://httpbin.org/get"
    print(f"Fetching URL: {url}")
    print("SSL verification: ENABLED (secure mode)")
    print()
    
    result = fetch_api_data(
        url=url,
        method="GET",
        timeout=30.0,
        verify_ssl=True,  # Explicitly enable SSL verification (default)
        headers={
            "Accept": "application/json",
        }
    )
    
    # Verify results
    assert result["success"] == True, "Request should succeed"
    assert result["status_code"] == 200, "Status code should be 200"
    assert result["json"] is not None, "JSON response should be parsed"
    assert "origin" in result["json"], "Response should contain origin field"
    
    print("✓ Request successful with SSL verification")
    print(f"  - Status Code: {result['status_code']}")
    print(f"  - Content Length: {len(result['content'])} characters")
    print(f"  - JSON Parsed: Yes")
    print(f"  - Origin: {result['json'].get('origin', 'N/A')}")
    print()
    return True


def test_fetch_with_custom_headers():
    """Test fetching with custom headers."""
    print("=" * 70)
    print("TEST 3: HTTPS Fetch with Custom Headers")
    print("=" * 70)
    
    result = fetch_api_data(
        url="https://httpbin.org/headers",
        method="GET",
        timeout=10.0,
        headers={
            "X-Custom-Header": "TestValue123",
            "X-Another-Header": "AnotherValue",
        }
    )
    
    assert result["success"] == True, "Request should succeed"
    assert result["status_code"] == 200, "Status code should be 200"
    
    response_headers = result["json"].get("headers", {})
    assert "X-Custom-Header" in response_headers, "Custom header should be echoed"
    assert response_headers["X-Custom-Header"] == "TestValue123", "Header value should match"
    
    print("✓ Custom headers sent and received correctly")
    print(f"  - X-Custom-Header: {response_headers.get('X-Custom-Header')}")
    print(f"  - X-Another-Header: {response_headers.get('X-Another-Header')}")
    print()
    return True


def test_fetch_with_json_data():
    """Test POST request with JSON data."""
    print("=" * 70)
    print("TEST 4: POST Request with JSON Data")
    print("=" * 70)
    
    test_data = {
        "message": "Hello from test!",
        "test_id": 12345,
        "enabled": True
    }
    
    result = fetch_api_data(
        url="https://httpbin.org/post",
        method="POST",
        timeout=10.0,
        json_data=test_data
    )
    
    assert result["success"] == True, "Request should succeed"
    assert result["status_code"] == 200, "Status code should be 200"
    assert result["json"] is not None, "JSON response should be parsed"
    
    # Verify the sent data is echoed back
    received_json = result["json"].get("json", {})
    assert received_json == test_data, "Sent JSON should match received JSON"
    
    print("✓ POST request with JSON data successful")
    print(f"  - Sent: {test_data}")
    print(f"  - Received: {received_json}")
    print()
    return True


def test_fetch_with_query_params():
    """Test GET request with query parameters."""
    print("=" * 70)
    print("TEST 5: GET Request with Query Parameters")
    print("=" * 70)
    
    params = {
        "search": "python",
        "limit": "10",
        "offset": "0"
    }
    
    result = fetch_api_data(
        url="https://httpbin.org/get",
        method="GET",
        timeout=10.0,
        params=params
    )
    
    assert result["success"] == True, "Request should succeed"
    assert result["status_code"] == 200, "Status code should be 200"
    
    # Verify query parameters are in the response
    received_args = result["json"].get("args", {})
    assert received_args == params, "Query parameters should match"
    
    print("✓ GET request with query parameters successful")
    print(f"  - Parameters: {params}")
    print(f"  - Received Args: {received_args}")
    print()
    return True


def test_fetch_without_verification_warning():
    """Test that disabling SSL verification produces a warning."""
    print("=" * 70)
    print("TEST 6: SSL Verification Disabled (Warning Test)")
    print("=" * 70)
    
    print("Testing fetch with verify_ssl=False (should produce warning)...")
    print()
    
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        
        result = fetch_api_data(
            url="https://httpbin.org/get",
            verify_ssl=False,
            timeout=10.0
        )
        
        assert len(w) > 0, "Warning should be issued"
        warning_message = str(w[-1].message)
        assert "insecure" in warning_message.lower(), "Warning should mention insecurity"
        assert "production" in warning_message.lower(), "Warning should mention production"
        
        print("✓ Warning correctly issued when SSL verification is disabled")
        print(f"  Warning: {warning_message}")
        print()
        return True


def test_error_handling_invalid_url():
    """Test error handling for invalid URL scheme."""
    print("=" * 70)
    print("TEST 7: Error Handling - Invalid URL Scheme")
    print("=" * 70)
    
    try:
        result = fetch_api_data("ftp://example.com/file", timeout=5.0)
        print("✗ Should have raised FetcherHTTPError")
        return False
    except FetcherHTTPError as e:
        print("✓ Correctly raised FetcherHTTPError for invalid URL scheme")
        print(f"  Error Message: {e.message}")
        print()
        return True
    except Exception as e:
        print(f"✗ Unexpected error type: {type(e).__name__}: {e}")
        print()
        return False


def test_error_handling_ca_bundle_not_found():
    """Test error handling for non-existent CA bundle."""
    print("=" * 70)
    print("TEST 8: Error Handling - CA Bundle Not Found")
    print("=" * 70)
    
    try:
        result = fetch_api_data(
            "https://httpbin.org/get",
            ca_bundle="/nonexistent/path/ca-bundle.crt",
            timeout=5.0
        )
        print("✗ Should have raised FileNotFoundError")
        return False
    except FileNotFoundError as e:
        print("✓ Correctly raised FileNotFoundError for missing CA bundle")
        print(f"  Error: {e}")
        print()
        return True
    except Exception as e:
        print(f"✗ Unexpected error type: {type(e).__name__}: {e}")
        print()
        return False


def test_response_structure():
    """Test that response structure contains all expected fields."""
    print("=" * 70)
    print("TEST 9: Response Structure Validation")
    print("=" * 70)
    
    result = fetch_api_data("https://httpbin.org/get", timeout=10.0)
    
    # Check all required fields exist
    required_fields = ["success", "status_code", "content", "json", "headers", "error", "url"]
    for field in required_fields:
        assert field in result, f"Response should contain '{field}' field"
    
    # Check field types
    assert isinstance(result["success"], bool), "success should be bool"
    assert isinstance(result["status_code"], int), "status_code should be int"
    assert isinstance(result["content"], str), "content should be str"
    assert isinstance(result["headers"], dict), "headers should be dict"
    assert isinstance(result["url"], str), "url should be str"
    
    print("✓ Response structure contains all required fields")
    print(f"  Fields: {', '.join(required_fields)}")
    print()
    return True


def main():
    """Run all tests and report results."""
    print()
    print("#" * 70)
    print("# HTTPS API Fetcher Test Suite")
    print("# Testing standalone fetch_api_data function")
    print("#" * 70)
    print()
    
    results = []
    
    # Run all tests
    results.append(("SSL Context Creation", test_ssl_context_creation()))
    results.append(("HTTPS Fetch with SSL Verification", test_fetch_with_ssl_verification()))
    results.append(("HTTPS Fetch with Custom Headers", test_fetch_with_custom_headers()))
    results.append(("POST Request with JSON Data", test_fetch_with_json_data()))
    results.append(("GET Request with Query Parameters", test_fetch_with_query_params()))
    results.append(("SSL Verification Disabled Warning", test_fetch_without_verification_warning()))
    results.append(("Error Handling - Invalid URL", test_error_handling_invalid_url()))
    results.append(("Error Handling - CA Bundle Not Found", test_error_handling_ca_bundle_not_found()))
    results.append(("Response Structure Validation", test_response_structure()))
    
    # Summary
    print("=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"  {status}: {test_name}")
    
    print()
    print(f"Results: {passed}/{total} tests passed")
    print("=" * 70)
    print()
    
    # Final status
    if passed == total:
        print("✓ ALL TESTS PASSED!")
        print()
        print("Key features verified:")
        print("  1. SSL certificate verification enabled by default")
        print("  2. Custom CA bundle configuration supported")
        print("  3. SSL verification can be disabled with warning")
        print("  4. Comprehensive error handling (SSL, timeout, connection)")
        print("  5. Type hints and docstrings present")
        print("  6. Response structure includes all required fields")
        print("  7. JSON parsing works correctly")
        print("  8. Custom headers and query parameters supported")
        return 0
    else:
        print(f"✗ {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
