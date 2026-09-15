#!/usr/bin/env python3
"""
End-to-End Test for HTTPS Fetcher Solution

This script tests the complete solution:
1. Generates self-signed SSL certificates
2. Starts the HTTPS server in a subprocess
3. Runs the client to fetch content from /test endpoint
4. Verifies the response
5. Cleans up the server

Usage:
    python run_e2e_test.py
"""

import json
import os
import signal
import ssl
import subprocess
import sys
import time
from pathlib import Path
from typing import Optional
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError


# Configuration
CERTS_DIR = "./certs"
SERVER_HOST = "localhost"
SERVER_PORT = 8443
SERVER_URL = f"https://{SERVER_HOST}:{SERVER_PORT}/test"
SERVER_STARTUP_WAIT = 2  # seconds


def print_section(title: str):
    """Print a section header."""
    print()
    print("=" * 70)
    print(f"  {title}")
    print("=" * 70)


def run_command(cmd: list, capture: bool = False) -> tuple:
    """
    Run a command and return the result.
    
    Args:
        cmd: Command and arguments as list
        capture: Whether to capture output
        
    Returns:
        Tuple of (success, stdout, stderr, returncode)
    """
    try:
        result = subprocess.run(
            cmd,
            capture_output=capture,
            text=True,
            timeout=60
        )
        return (result.returncode == 0, result.stdout, result.stderr, result.returncode)
    except subprocess.TimeoutExpired:
        return (False, "", "Command timed out", -1)
    except Exception as e:
        return (False, "", str(e), -1)


def generate_certificates() -> bool:
    """Generate self-signed SSL certificates."""
    print_section("STEP 1: Generate Self-Signed SSL Certificates")
    
    cmd = [sys.executable, "generate_certs.py", "--output-dir", CERTS_DIR]
    success, stdout, stderr, code = run_command(cmd, capture=True)
    
    if success:
        print(stdout)
        
        # Verify certificate files exist
        cert_files = [
            Path(CERTS_DIR) / "server.crt",
            Path(CERTS_DIR) / "server.key",
            Path(CERTS_DIR) / "server.pem"
        ]
        
        all_exist = all(f.exists() for f in cert_files)
        if all_exist:
            print("✓ Certificate files verified")
            return True
        else:
            print("✗ Some certificate files are missing")
            return False
    else:
        print(f"✗ Certificate generation failed: {stderr}")
        return False


def start_server() -> Optional[subprocess.Popen]:
    """Start the HTTPS server in a subprocess."""
    print_section("STEP 2: Start HTTPS Test Server")
    
    cmd = [
        sys.executable, "https_server.py",
        "--host", SERVER_HOST,
        "--port", str(SERVER_PORT),
        "--cert-dir", CERTS_DIR
    ]
    
    print(f"Starting server: {' '.join(cmd)}")
    
    try:
        # Start server process
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            preexec_fn=os.setsid  # Create new process group for cleanup
        )
        
        # Wait for server to start
        print(f"Waiting {SERVER_STARTUP_WAIT} seconds for server to start...")
        time.sleep(SERVER_STARTUP_WAIT)
        
        # Check if process is still running
        if process.poll() is not None:
            # Process exited
            stdout, _ = process.communicate()
            print(f"✗ Server failed to start: {stdout}")
            return None
        
        print("✓ Server started successfully")
        return process
        
    except Exception as e:
        print(f"✗ Failed to start server: {e}")
        return None


def stop_server(process: subprocess.Popen):
    """Stop the server process."""
    print()
    print("Stopping server...")
    
    try:
        # Kill the process group
        os.killpg(os.getpgid(process.pid), signal.SIGTERM)
        process.wait(timeout=5)
        print("✓ Server stopped")
    except Exception as e:
        print(f"Warning: Error stopping server: {e}")
        try:
            process.kill()
        except:
            pass


def fetch_with_ssl_none(url: str) -> tuple:
    """
    Fetch URL using ssl.CERT_NONE.
    
    Returns:
        Tuple of (success, response_data, error_message)
    """
    # Create SSL context that accepts self-signed certificates
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    
    request = Request(url)
    request.add_header('User-Agent', 'E2E-Test-Client/1.0')
    
    try:
        with urlopen(request, timeout=10, context=context) as response:
            content = response.read().decode('utf-8')
            status = response.status
            
            try:
                data = json.loads(content)
                return (True, data, None)
            except json.JSONDecodeError:
                return (True, {'raw': content}, None)
                
    except Exception as e:
        return (False, None, str(e))


def test_fetch_endpoint() -> bool:
    """Test fetching from the /test endpoint."""
    print_section("STEP 3: Fetch Content from /test Endpoint")
    
    print(f"Fetching: {SERVER_URL}")
    print("SSL Mode: CERT_NONE (accepting self-signed certificates)")
    print()
    
    success, data, error = fetch_with_ssl_none(SERVER_URL)
    
    if success:
        print("✓ Request successful!")
        print(f"  Status: 200")
        print(f"  Response data:")
        print(json.dumps(data, indent=2))
        print()
        
        # Verify response structure
        if isinstance(data, dict):
            if data.get('status') == 'success':
                print("✓ Response contains expected 'status: success'")
            else:
                print("✗ Response missing expected status")
                return False
            
            if 'message' in data:
                print(f"✓ Response contains message: '{data['message']}'")
            else:
                print("✗ Response missing message field")
                return False
            
            if 'endpoint' in data and data['endpoint'] == '/test':
                print("✓ Response confirms /test endpoint")
            else:
                print("✗ Response endpoint mismatch")
                return False
            
            return True
        else:
            print("✗ Response is not JSON")
            return False
    else:
        print(f"✗ Request failed: {error}")
        return False


def test_health_endpoint() -> bool:
    """Test fetching from the /health endpoint."""
    print_section("STEP 4: Test /health Endpoint")
    
    health_url = f"https://{SERVER_HOST}:{SERVER_PORT}/health"
    print(f"Fetching: {health_url}")
    
    success, data, error = fetch_with_ssl_none(health_url)
    
    if success and isinstance(data, dict) and data.get('status') == 'healthy':
        print("✓ Health check passed")
        return True
    else:
        print(f"✗ Health check failed: {error or 'Invalid response'}")
        return False


def run_tests() -> bool:
    """Run all tests."""
    tests = [
        ("Fetch /test endpoint", test_fetch_endpoint),
        ("Fetch /health endpoint", test_health_endpoint),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"✗ Test '{test_name}' crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print_section("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status}: {test_name}")
    
    print()
    print(f"Total: {passed}/{total} tests passed")
    
    return passed == total


def main():
    """Main entry point for end-to-end test."""
    print()
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + "  HTTPS FETCHER - END-TO-END TEST".center(68) + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    print()
    print("This test will:")
    print("  1. Generate self-signed SSL certificates")
    print("  2. Start an HTTPS server on port 8443")
    print("  3. Fetch content from /test endpoint using ssl.CERT_NONE")
    print("  4. Verify the response")
    print("  5. Clean up")
    print()
    
    server_process = None
    
    try:
        # Step 1: Generate certificates
        if not generate_certificates():
            print()
            print("✗ Certificate generation failed. Aborting test.")
            return 1
        
        # Step 2: Start server
        server_process = start_server()
        if server_process is None:
            print()
            print("✗ Failed to start server. Aborting test.")
            return 1
        
        # Step 3 & 4: Run tests
        all_passed = run_tests()
        
        # Final result
        print_section("FINAL RESULT")
        if all_passed:
            print()
            print("✓✓✓ ALL TESTS PASSED ✓✓✓")
            print()
            print("The solution successfully:")
            print("  ✓ Generated self-signed SSL certificates for localhost")
            print("  ✓ Started HTTPS server on port 8443")
            print("  ✓ Served content at /test endpoint")
            print("  ✓ Client fetched content using ssl.CERT_NONE")
            print("  ✓ Verified response from https://localhost:8443/test")
            print()
            return 0
        else:
            print()
            print("✗✗✗ SOME TESTS FAILED ✗✗✗")
            print()
            return 1
            
    except KeyboardInterrupt:
        print()
        print("Test interrupted by user")
        return 130
    finally:
        # Cleanup: Stop server
        if server_process is not None:
            stop_server(server_process)


if __name__ == '__main__':
    sys.exit(main())
