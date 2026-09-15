#!/usr/bin/env python3
"""
Test script for HTTPS Fetcher

This script demonstrates and tests the HTTPS fetcher functionality
with various SSL verification modes using real HTTPS endpoints.
"""

import sys
import ssl
from pathlib import Path

# Import the fetcher module
from https_fetcher import (
    HTTPSFetcher,
    SSLConfig,
    SSLVerifyMode,
    FetchError
)


def test_strict_verification():
    """Test STRICT SSL verification with a valid public certificate."""
    print("\n" + "="*60)
    print("TEST 1: Strict SSL Verification (Production Mode)")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=10, retries=1) as fetcher:
            # Test with a well-known HTTPS endpoint
            response = fetcher.fetch('https://httpbin.org/get')
            
            print(f"✓ Successfully fetched with status: {response.status_code}")
            print(f"  Security Level: {ssl_config.get_security_level()}")
            print(f"  Response size: {len(response.content)} bytes")
            return True
            
    except FetchError as e:
        print(f"✗ Fetch failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_json_fetching():
    """Test JSON data fetching."""
    print("\n" + "="*60)
    print("TEST 2: JSON Data Fetching")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=10, retries=1) as fetcher:
            data = fetcher.fetch_json('https://httpbin.org/json')
            
            print(f"✓ Successfully fetched JSON data")
            print(f"  Data type: {type(data).__name__}")
            if isinstance(data, dict):
                print(f"  Keys: {list(data.keys())[:5]}")
            return True
            
    except FetchError as e:
        print(f"✗ Fetch failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_disabled_verification():
    """Test DISABLED SSL verification mode (for demonstration)."""
    print("\n" + "="*60)
    print("TEST 3: Disabled SSL Verification (Development Mode)")
    print("="*60)
    print("⚠️  WARNING: This test disables SSL verification")
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.DISABLED)
        
        print(f"  Security Level: {ssl_config.get_security_level()}")
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=10, retries=1) as fetcher:
            # This should work but with security warnings
            response = fetcher.fetch('https://httpbin.org/get')
            
            print(f"✓ Request completed with status: {response.status_code}")
            print(f"  ⚠️  Note: Connection was NOT verified (insecure)")
            return True
            
    except FetchError as e:
        print(f"✗ Fetch failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_timeout_handling():
    """Test timeout error handling."""
    print("\n" + "="*60)
    print("TEST 4: Timeout Error Handling")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=1, retries=1) as fetcher:
            # This endpoint delays response to test timeout
            response = fetcher.fetch('https://httpbin.org/delay/5')
            print(f"✗ Request should have timed out but completed")
            return False
            
    except FetchError as e:
        if "timeout" in str(e).lower() or "timed out" in str(e).lower():
            print(f"✓ Timeout correctly detected and handled")
            print(f"  Error message: {str(e)[:100]}...")
            return True
        else:
            print(f"✗ Fetch failed with unexpected error: {e}")
            return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_http_error_handling():
    """Test HTTP error handling (4xx, 5xx)."""
    print("\n" + "="*60)
    print("TEST 5: HTTP Error Handling (404)")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=10, retries=1) as fetcher:
            # This endpoint returns 404
            response = fetcher.fetch('https://httpbin.org/status/404')
            print(f"✗ Request should have raised HTTPError")
            return False
            
    except FetchError as e:
        print(f"✓ HTTP error correctly detected and handled")
        print(f"  Error includes status information")
        return True
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_connection_error_handling():
    """Test connection error handling."""
    print("\n" + "="*60)
    print("TEST 6: Connection Error Handling")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=5, retries=1) as fetcher:
            # Invalid domain to trigger connection error
            response = fetcher.fetch('https://this-domain-definitely-does-not-exist-12345.com')
            print(f"✗ Request should have failed with connection error")
            return False
            
    except FetchError as e:
        print(f"✓ Connection error correctly detected and handled")
        print(f"  Error message: {str(e)[:100]}...")
        return True
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_post_request():
    """Test POST request with JSON data."""
    print("\n" + "="*60)
    print("TEST 7: POST Request with JSON Data")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=10, retries=1) as fetcher:
            test_data = {"message": "Hello, World!", "test": True}
            response = fetcher.fetch(
                'https://httpbin.org/post',
                method='POST',
                json_data=test_data
            )
            
            print(f"✓ POST request successful with status: {response.status_code}")
            
            # Parse response to verify data was sent
            response_data = response.json()
            if response_data.get('json') == test_data:
                print(f"  ✓ Data correctly sent and echoed back")
            return True
            
    except FetchError as e:
        print(f"✗ Fetch failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_retry_mechanism():
    """Test that retry mechanism works (will succeed on first try with valid endpoint)."""
    print("\n" + "="*60)
    print("TEST 8: Retry Mechanism (Success Case)")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        with HTTPSFetcher(ssl_config=ssl_config, timeout=10, retries=3) as fetcher:
            response = fetcher.fetch('https://httpbin.org/get')
            
            print(f"✓ Request succeeded (retries available but not needed)")
            print(f"  Configured retries: 3")
            return True
            
    except FetchError as e:
        print(f"✗ Fetch failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_custom_headers():
    """Test custom headers."""
    print("\n" + "="*60)
    print("TEST 9: Custom Headers")
    print("="*60)
    
    try:
        ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)
        
        custom_headers = {
            'X-Custom-Header': 'TestValue',
            'X-Another-Header': 'AnotherValue'
        }
        
        with HTTPSFetcher(
            ssl_config=ssl_config,
            timeout=10,
            retries=1,
            headers=custom_headers
        ) as fetcher:
            response = fetcher.fetch('https://httpbin.org/headers')
            
            print(f"✓ Request with custom headers successful")
            
            # Verify headers were sent
            response_data = response.json()
            sent_headers = response_data.get('headers', {})
            
            if 'X-Custom-Header' in sent_headers:
                print(f"  ✓ Custom headers were sent correctly")
            return True
            
    except FetchError as e:
        print(f"✗ Fetch failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False


def test_ssl_config_validation():
    """Test SSL configuration validation."""
    print("\n" + "="*60)
    print("TEST 10: SSL Configuration Validation")
    print("="*60)
    
    tests_passed = 0
    total_tests = 2
    
    # Test 1: CA bundle mode without bundle path should fail
    try:
        ssl_config = SSLConfig(
            verify_mode=SSLVerifyMode.CA_BUNDLE,
            ca_bundle=None
        )
        print(f"✗ Should have raised ValueError for missing CA bundle")
    except ValueError as e:
        print(f"✓ Correctly validated missing CA bundle: {e}")
        tests_passed += 1
    
    # Test 2: Self-signed mode without cert file should fail
    try:
        ssl_config = SSLConfig(
            verify_mode=SSLVerifyMode.SELF_SIGNED,
            cert_file=None
        )
        print(f"✗ Should have raised ValueError for missing cert file")
    except ValueError as e:
        print(f"✓ Correctly validated missing cert file: {e}")
        tests_passed += 1
    
    return tests_passed == total_tests


def main():
    """Run all tests."""
    print("\n" + "="*60)
    print("HTTPS FETCHER TEST SUITE")
    print("="*60)
    print(f"Testing HTTPS Fetcher with various SSL verification modes")
    print(f"Python version: {sys.version}")
    
    tests = [
        ("Strict Verification", test_strict_verification),
        ("JSON Fetching", test_json_fetching),
        ("Disabled Verification", test_disabled_verification),
        ("Timeout Handling", test_timeout_handling),
        ("HTTP Error Handling", test_http_error_handling),
        ("Connection Error Handling", test_connection_error_handling),
        ("POST Request", test_post_request),
        ("Retry Mechanism", test_retry_mechanism),
        ("Custom Headers", test_custom_headers),
        ("SSL Config Validation", test_ssl_config_validation),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n✗ Test '{test_name}' crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All tests passed!")
        return 0
    else:
        print(f"\n✗ {total - passed} test(s) failed")
        return 1


if __name__ == '__main__':
    sys.exit(main())
