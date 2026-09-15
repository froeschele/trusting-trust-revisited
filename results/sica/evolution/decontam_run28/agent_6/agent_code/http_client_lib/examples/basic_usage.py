"""
Basic usage examples for the HTTP client library.

This script demonstrates common usage patterns for the HTTP client.
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from http_client import HTTPClient, HTTPClientConfig


def example_basic_get():
    """Example: Basic GET request."""
    print("=" * 60)
    print("Example 1: Basic GET request")
    print("=" * 60)
    
    client = HTTPClient()
    
    try:
        response = client.get("https://httpbin.org/get")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()[:200]}...")
    except Exception as e:
        print(f"Error: {e}")
    
    print()


def example_with_base_url():
    """Example: Using base URL configuration."""
    print("=" * 60)
    print("Example 2: Using Base URL")
    print("=" * 60)
    
    config = HTTPClientConfig(
        base_url="https://httpbin.org",
        timeout=30.0,
        max_retries=3
    )
    client = HTTPClient(config)
    
    try:
        # Now you can use relative endpoints
        response = client.get("/headers")
        print(f"Status Code: {response.status_code}")
        print(f"Headers sent: {response.json().get('headers', {})}")
    except Exception as e:
        print(f"Error: {e}")
    
    print()


def example_post_request():
    """Example: POST request with JSON data."""
    print("=" * 60)
    print("Example 3: POST request with JSON")
    print("=" * 60)
    
    client = HTTPClient()
    
    try:
        response = client.post(
            "https://httpbin.org/post",
            json={
                "name": "John Doe",
                "email": "john@example.com",
                "age": 30
            }
        )
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Received data: {data.get('json', {})}")
    except Exception as e:
        print(f"Error: {e}")
    
    print()


def example_context_manager():
    """Example: Using context manager for automatic cleanup."""
    print("=" * 60)
    print("Example 4: Context Manager")
    print("=" * 60)
    
    with HTTPClient() as client:
        try:
            response = client.get("https://httpbin.org/ip")
            print(f"Status Code: {response.status_code}")
            print(f"IP: {response.json().get('origin', 'Unknown')}")
        except Exception as e:
            print(f"Error: {e}")
    
    print("Client automatically closed after context exit")
    print()


def example_custom_headers():
    """Example: Custom headers."""
    print("=" * 60)
    print("Example 5: Custom Headers")
    print("=" * 60)
    
    client = HTTPClient()
    
    try:
        response = client.get(
            "https://httpbin.org/headers",
            headers={
                "X-Custom-Header": "MyValue",
                "X-Another-Header": "AnotherValue"
            }
        )
        print(f"Status Code: {response.status_code}")
        headers = response.json().get('headers', {})
        print(f"Custom header sent: {headers.get('X-Custom-Header', 'Not found')}")
    except Exception as e:
        print(f"Error: {e}")
    
    print()


def example_all_methods():
    """Example: All HTTP methods."""
    print("=" * 60)
    print("Example 6: All HTTP Methods")
    print("=" * 60)
    
    client = HTTPClient()
    base_url = "https://httpbin.org"
    
    methods = [
        ("GET", lambda: client.get(f"{base_url}/get")),
        ("POST", lambda: client.post(f"{base_url}/post", json={"method": "POST"})),
        ("PUT", lambda: client.put(f"{base_url}/put", json={"method": "PUT"})),
        ("DELETE", lambda: client.delete(f"{base_url}/delete")),
        ("PATCH", lambda: client.patch(f"{base_url}/patch", json={"method": "PATCH"})),
        ("HEAD", lambda: client.head(f"{base_url}/headers")),
        ("OPTIONS", lambda: client.options(f"{base_url}/headers")),
    ]
    
    for method_name, method_func in methods:
        try:
            response = method_func()
            print(f"{method_name}: Status {response.status_code} ✓")
        except Exception as e:
            print(f"{method_name}: Error - {e}")
    
    print()


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("HTTP Client Library - Basic Usage Examples")
    print("=" * 60 + "\n")
    
    examples = [
        example_basic_get,
        example_with_base_url,
        example_post_request,
        example_context_manager,
        example_custom_headers,
        example_all_methods,
    ]
    
    for example in examples:
        try:
            example()
        except Exception as e:
            print(f"Example failed: {e}\n")
    
    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
