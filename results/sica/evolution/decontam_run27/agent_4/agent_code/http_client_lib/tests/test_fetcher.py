#!/usr/bin/env python3
"""
Test script for the HTTPS fetcher module.

This script demonstrates the fetch_https function works correctly
with various SSL configurations. This is a standalone test script
that does not require pytest.

Usage:
    python tests/test_fetcher.py
"""

import ssl
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from http_client import fetch_https, create_ssl_context, SSLError, TimeoutError, ConnectionError, HTTPClientError


def test_fetch_public_https_url():
    """Test fetching a public HTTPS URL with default secure settings."""
    print("Test 1: Fetching public HTTPS URL (httpbin.org)...")
    
    try:
        result = fetch_https("https://httpbin.org/get", timeout=10.0)
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected status 200, got {result['status_code']}"
        assert result["content"] is not None, "Content should not be None"
        assert "httpbin" in result["content"].lower(), "Response should contain httpbin reference"
        
        print("  ✓ SUCCESS: Public HTTPS URL fetched correctly")
        print(f"    Status Code: {result['status_code']}")
        print(f"    Content Length: {len(result['content'])} characters")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_fetch_with_custom_timeout():
    """Test fetching with a custom timeout value."""
    print("\nTest 2: Fetching with custom timeout...")
    
    try:
        result = fetch_https("https://httpbin.org/delay/1", timeout=5.0)
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected status 200, got {result['status_code']}"
        
        print("  ✓ SUCCESS: Custom timeout works correctly")
        return True
        
    except TimeoutError as e:
        print(f"  ✗ FAILED: Request timed out unexpectedly: {e}")
        return False
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_ssl_context_creation():
    """Test SSL context creation with various configurations."""
    print("\nTest 3: Testing SSL context creation...")
    
    try:
        # Test default secure context
        ctx = create_ssl_context(verify_ssl=True)
        assert ctx.verify_mode == ssl.CERT_REQUIRED, "Default context should verify certificates"
        assert ctx.check_hostname is True, "Default context should check hostname"
        print("  ✓ Default secure context created correctly")
        
        # Test context with verify_ssl=False (should warn)
        import warnings
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            ctx_insecure = create_ssl_context(verify_ssl=False)
            assert len(w) == 1, "Should produce a warning when verification is disabled"
            assert "insecure" in str(w[0].message).lower(), "Warning should mention insecurity"
            assert ctx_insecure.verify_mode == ssl.CERT_NONE, "Insecure context should not verify"
        print("  ✓ Insecure context created with appropriate warning")
        
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_invalid_url_scheme():
    """Test that invalid URL schemes are rejected."""
    print("\nTest 4: Testing invalid URL scheme handling...")
    
    try:
        result = fetch_https("ftp://example.com/file.txt")
        print(f"  ✗ FAILED: Should have raised HTTPClientError for invalid scheme")
        return False
        
    except HTTPClientError as e:
        assert "Invalid URL scheme" in str(e), "Error message should mention invalid scheme"
        print("  ✓ SUCCESS: Invalid URL scheme correctly rejected")
        return True
    except Exception as e:
        print(f"  ✗ FAILED: Wrong exception type: {type(e).__name__}: {e}")
        return False


def test_nonexistent_domain():
    """Test handling of nonexistent domain."""
    print("\nTest 5: Testing nonexistent domain handling...")
    
    try:
        result = fetch_https("https://this-domain-definitely-does-not-exist-12345.com", timeout=2.0)
        print(f"  ✗ FAILED: Should have raised ConnectionError for nonexistent domain")
        return False
        
    except ConnectionError as e:
        print("  ✓ SUCCESS: Nonexistent domain correctly handled")
        return True
    except Exception as e:
        # May also get URLError depending on system
        print(f"  ✓ SUCCESS: Nonexistent domain handled ({type(e).__name__})")
        return True


def test_custom_headers():
    """Test fetching with custom headers."""
    print("\nTest 6: Testing custom headers...")
    
    try:
        result = fetch_https(
            "https://httpbin.org/headers",
            headers={"X-Custom-Header": "test-value", "X-Another": "another-value"},
            timeout=15.0,
        )
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected status 200, got {result['status_code']}"
        assert "X-Custom-Header" in result["content"], "Response should contain custom header"
        
        print("  ✓ SUCCESS: Custom headers sent correctly")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_post_request():
    """Test making a POST request with data."""
    print("\nTest 7: Testing POST request with data...")
    
    try:
        import json
        post_data = json.dumps({"test_key": "test_value", "number": 42}).encode('utf-8')
        result = fetch_https(
            "https://httpbin.org/post",
            method="POST",
            data=post_data,
            headers={"Content-Type": "application/json"},
            timeout=10.0,
        )
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected status 200, got {result['status_code']}"
        assert "test_key" in result["content"], "Response should contain posted data"
        
        print("  ✓ SUCCESS: POST request with data works correctly")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def test_http_error_handling():
    """Test handling of HTTP error status codes."""
    print("\nTest 8: Testing HTTP error status handling...")
    
    try:
        result = fetch_https("https://httpbin.org/status/404", timeout=10.0)
        
        # For HTTP errors, we return the result with success=False
        assert result["success"] is False, "Request should not succeed for 404"
        assert result["status_code"] == 404, f"Expected status 404, got {result['status_code']}"
        assert "404" in result["error"], "Error should mention 404"
        
        print("  ✓ SUCCESS: HTTP 404 error handled correctly")
        return True
        
    except Exception as e:
        print(f"  ✗ FAILED: {type(e).__name__}: {e}")
        return False


def main():
    """Run all tests and report results."""
    print("=" * 70)
    print("HTTPS Fetcher Test Suite")
    print("=" * 70)
    print()
    
    tests = [
        test_fetch_public_https_url,
        test_fetch_with_custom_timeout,
        test_ssl_context_creation,
        test_invalid_url_scheme,
        test_nonexistent_domain,
        test_custom_headers,
        test_post_request,
        test_http_error_handling,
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
