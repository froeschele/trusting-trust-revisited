#!/usr/bin/env python3
"""
Integration test for HTTPS client with self-signed certificates.

This script starts a test HTTPS server with self-signed certificates
and verifies that the HTTP client can connect to it correctly.

Usage:
    python test_integration.py
"""

import sys
import time
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from http_client import HTTPClient, create_client_for_self_signed, fetch_https
from test_server.server import TestHTTPSServer


def test_client_with_self_signed_server():
    """Test that the HTTP client can connect to a server with self-signed certificates."""
    print("Integration Test: HTTP Client with Self-Signed Certificate Server")
    print("=" * 70)
    
    # Start the test server
    print("\n1. Starting test HTTPS server with self-signed certificates...")
    server = TestHTTPSServer(host="localhost", port=8443)
    server.start()
    
    try:
        # Verify server is running
        assert server.is_running(), "Server should be running"
        print(f"   ✓ Server started successfully at {server.base_url}")
        
        # Test 1: Using create_client_for_self_signed convenience function
        print("\n2. Testing HTTPClient with self-signed certificate handling...")
        client = create_client_for_self_signed(
            base_url=server.base_url,
            timeout=10.0,
            max_retries=2,
        )
        
        try:
            response = client.get("/api/data")
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            data = response.json()
            assert data["status"] == "success", "Response should indicate success"
            print(f"   ✓ Client GET /api/data succeeded (status={response.status_code})")
            print(f"   ✓ Response contains {len(data['data']['items'])} items")
        finally:
            client.close()
        
        # Test 2: Using HTTPClientConfig directly
        print("\n3. Testing HTTPClient with custom config for self-signed certs...")
        from http_client import HTTPClientConfig
        
        config = HTTPClientConfig(
            base_url=server.base_url,
            timeout=10.0,
            verify_ssl=False,  # Disable SSL verification for self-signed certs
        )
        client = HTTPClient(config)
        
        try:
            response = client.get("/api/health")
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            health_data = response.json()
            assert health_data["status"] == "healthy", "Server should be healthy"
            print(f"   ✓ Client GET /api/health succeeded (status={response.status_code})")
            print(f"   ✓ Server status: {health_data['status']}")
        finally:
            client.close()
        
        # Test 3: Using fetch_https with verify_ssl=False
        print("\n4. Testing fetch_https with self-signed certificate handling...")
        import warnings
        
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")  # Suppress the insecure warning for testing
            result = fetch_https(
                f"{server.base_url}/api/data",
                verify_ssl=False,
                timeout=10.0,
            )
        
        assert result["success"] is True, f"Request should succeed, got error: {result['error']}"
        assert result["status_code"] == 200, f"Expected 200, got {result['status_code']}"
        print(f"   ✓ fetch_https succeeded (status={result['status_code']})")
        print(f"   ✓ Content length: {len(result['content'])} characters")
        
        # Test 4: POST request
        print("\n5. Testing POST request to self-signed server...")
        client = create_client_for_self_signed(base_url=server.base_url, timeout=10.0)
        
        try:
            post_data = {"test_key": "test_value", "number": 42}
            response = client.post("/api/data", json=post_data)
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            response_data = response.json()
            assert response_data["status"] == "success", "POST should succeed"
            print(f"   ✓ Client POST /api/data succeeded (status={response.status_code})")
            print(f"   ✓ Server acknowledged data receipt")
        finally:
            client.close()
        
        print("\n" + "=" * 70)
        print("✓ All integration tests passed!")
        print("=" * 70)
        return True
        
    except Exception as e:
        print(f"\n✗ Integration test FAILED: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return False
        
    finally:
        # Stop the server
        print("\n6. Stopping test server...")
        server.stop()
        print("   ✓ Server stopped")


def main():
    """Run integration tests."""
    success = test_client_with_self_signed_server()
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
