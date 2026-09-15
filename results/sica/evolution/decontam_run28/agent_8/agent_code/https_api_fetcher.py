#!/usr/bin/env python3
"""
Standalone HTTPS API Fetcher with comprehensive SSL certificate handling.

This module provides a clean, self-contained function for making HTTPS requests
to fetch data from APIs with proper SSL/TLS security handling.

Features:
    - SSL certificate verification enabled by default (secure mode)
    - Support for custom CA bundle paths for private CAs
    - Optional disabling of verification with clear warnings for self-signed certs
    - Comprehensive error handling for SSL, timeout, and connection errors
    - Configurable timeouts
    - Type hints for all parameters and return values
    - Production-ready with best practices for SSL/TLS security

Example:
    >>> # Simple GET request with default SSL verification
    >>> result = fetch_api_data("https://api.example.com/data")
    >>> if result["success"]:
    ...     print(f"Status: {result['status_code']}")
    ...     data = result["json"]  # Parsed JSON response

    >>> # Using custom CA bundle for private CA
    >>> result = fetch_api_data(
    ...     "https://internal.example.com/api",
    ...     ca_bundle="/etc/ssl/certs/internal-ca.crt"
    ... )

    >>> # For self-signed certificates (development only)
    >>> import warnings
    >>> with warnings.catch_warnings():
    ...     warnings.simplefilter("ignore")
    ...     result = fetch_api_data(
    ...         "https://localhost:8443/api",
    ...         verify_ssl=False
    ...     )
"""

import ssl
import socket
import json
import urllib.request
import urllib.error
import urllib.parse
import warnings
from typing import Optional, Dict, Any, Union, List
from pathlib import Path


# Custom exception classes for comprehensive error handling
class FetcherSSLError(Exception):
    """Exception raised when SSL/TLS verification fails."""

    def __init__(self, message: str, original_exception: Optional[Exception] = None):
        super().__init__(message)
        self.message = message
        self.original_exception = original_exception


class FetcherTimeoutError(Exception):
    """Exception raised when a request times out."""

    def __init__(self, message: str, original_exception: Optional[Exception] = None):
        super().__init__(message)
        self.message = message
        self.original_exception = original_exception


class FetcherConnectionError(Exception):
    """Exception raised when a connection cannot be established."""

    def __init__(self, message: str, original_exception: Optional[Exception] = None):
        super().__init__(message)
        self.message = message
        self.original_exception = original_exception


class FetcherHTTPError(Exception):
    """Exception raised for HTTP-related errors."""

    def __init__(self, message: str, original_exception: Optional[Exception] = None):
        super().__init__(message)
        self.message = message
        self.original_exception = original_exception


def create_ssl_context(
    ca_bundle: Optional[Union[str, Path]] = None,
    verify_ssl: bool = True,
) -> ssl.SSLContext:
    """
    Create an SSL context for HTTPS requests with configurable verification.

    Args:
        ca_bundle: Path to a custom CA bundle file. If None, uses system
                   CA certificates.
        verify_ssl: Whether to verify SSL certificates. Default is True
                    (secure). Set to False only for self-signed certificates
                    in development/testing environments.

    Returns:
        ssl.SSLContext: Configured SSL context with appropriate verification settings.

    Raises:
        FileNotFoundError: If the specified CA bundle file does not exist.
        ValueError: If the CA bundle path is invalid.

    Example:
        >>> # Default secure context with system CA certificates
        >>> ctx = create_ssl_context()

        >>> # Context with custom CA bundle
        >>> ctx = create_ssl_context(ca_bundle="/path/to/ca-bundle.crt")

        >>> # Context for self-signed certificates (insecure)
        >>> ctx = create_ssl_context(verify_ssl=False)
    """
    if verify_ssl:
        # Create a secure SSL context with certificate verification
        if ca_bundle is not None:
            ca_path = Path(ca_bundle) if isinstance(ca_bundle, str) else ca_bundle
            if not ca_path.exists():
                raise FileNotFoundError(f"CA bundle file not found: {ca_path}")
            if not ca_path.is_file():
                raise ValueError(f"CA bundle path is not a file: {ca_path}")

            # Create context with custom CA bundle
            ssl_context = ssl.create_default_context(cafile=str(ca_path))
        else:
            # Create context with system CA certificates (default secure behavior)
            ssl_context = ssl.create_default_context()

        # Ensure strict verification
        ssl_context.check_hostname = True
        ssl_context.verify_mode = ssl.CERT_REQUIRED
    else:
        # WARNING: Disabling SSL verification - only for development/testing
        warnings.warn(
            "SSL certificate verification is disabled. This is insecure and "
            "should only be used for self-signed certificates in development "
            "or testing environments. Never use in production.",
            UserWarning,
            stacklevel=2,
        )
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

    return ssl_context


def fetch_api_data(
    url: str,
    method: str = "GET",
    timeout: float = 30.0,
    verify_ssl: bool = True,
    ca_bundle: Optional[Union[str, Path]] = None,
    headers: Optional[Dict[str, str]] = None,
    data: Optional[bytes] = None,
    json_data: Optional[Dict[str, Any]] = None,
    params: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    """
    Fetch data from an HTTPS API with comprehensive SSL certificate handling.

    This function provides a secure, production-ready way to make HTTPS requests
    to APIs with proper SSL/TLS verification, error handling, and response parsing.

    Args:
        url: The API URL to fetch (must start with http:// or https://).
        method: HTTP method to use (GET, POST, PUT, DELETE, etc.). Default: "GET".
        timeout: Request timeout in seconds. Default: 30.0.
        verify_ssl: Whether to verify SSL certificates. Default: True (secure).
                    Set to False only for self-signed certificates in development.
        ca_bundle: Path to a custom CA bundle file. If None, uses system
                   CA certificates. Useful for private CAs.
        headers: Optional dictionary of HTTP headers to include in the request.
        data: Optional request body data (bytes) for POST/PUT requests.
        json_data: Optional dictionary to be sent as JSON in the request body.
                   If provided, Content-Type header will be set to application/json.
        params: Optional dictionary of query parameters to append to the URL.

    Returns:
        dict: A dictionary containing:
            - 'success' (bool): True if the request succeeded without errors.
            - 'status_code' (int|None): HTTP status code (e.g., 200, 404, 500).
            - 'content' (str|None): Raw response content as string.
            - 'json' (Any|None): Parsed JSON response, or None if not valid JSON.
            - 'headers' (dict|None): Response headers as dictionary.
            - 'error' (str|None): Error message if request failed.
            - 'url' (str): The URL that was fetched.

    Raises:
        FetcherSSLError: If SSL/TLS verification fails.
        FetcherTimeoutError: If the request times out.
        FetcherConnectionError: If the connection cannot be established.
        FetcherHTTPError: For other HTTP-related errors.
        FileNotFoundError: If the specified CA bundle file does not exist.

    Example:
        >>> # Simple GET request with default SSL verification
        >>> result = fetch_api_data("https://httpbin.org/get")
        >>> if result["success"]:
        ...     print(f"Status: {result['status_code']}")
        ...     print(f"Data: {result['json']}")

        >>> # POST request with JSON data
        >>> result = fetch_api_data(
        ...     "https://httpbin.org/post",
        ...     method="POST",
        ...     json_data={"key": "value"},
        ...     timeout=10.0
        ... )

        >>> # Using custom CA bundle for private CA
        >>> result = fetch_api_data(
        ...     "https://internal.example.com/api",
        ...     ca_bundle="/etc/ssl/certs/internal-ca.crt"
        ... )

        >>> # For self-signed certificates (development only)
        >>> import warnings
        >>> with warnings.catch_warnings():
        ...     warnings.simplefilter("ignore")
        ...     result = fetch_api_data(
        ...         "https://localhost:8443/api",
        ...         verify_ssl=False,
        ...         timeout=5.0
        ...     )

        >>> # With query parameters
        >>> result = fetch_api_data(
        ...     "https://api.example.com/search",
        ...     params={"q": "python", "limit": "10"}
        ... )
    """
    result: Dict[str, Any] = {
        "success": False,
        "status_code": None,
        "content": None,
        "json": None,
        "headers": None,
        "error": None,
        "url": url,
    }

    # Validate URL scheme
    if not url.startswith(("http://", "https://")):
        error_msg = f"Invalid URL scheme: {url}. URL must start with http:// or https://"
        result["error"] = error_msg
        raise FetcherHTTPError(error_msg)

    # Build URL with query parameters if provided
    if params:
        query_string = urllib.parse.urlencode(params)
        separator = "&" if "?" in url else "?"
        url = f"{url}{separator}{query_string}"
        result["url"] = url

    # Create SSL context with appropriate verification settings
    try:
        ssl_context = create_ssl_context(ca_bundle=ca_bundle, verify_ssl=verify_ssl)
    except (FileNotFoundError, ValueError) as e:
        error_msg = f"SSL configuration error: {e}"
        result["error"] = error_msg
        raise

    # Prepare request headers
    request_headers: Dict[str, str] = {
        "User-Agent": "Python-API-Fetcher/1.0",
        "Accept": "application/json, */*",
    }

    # Handle request data
    request_data: Optional[bytes] = data
    if json_data is not None:
        request_data = json.dumps(json_data).encode("utf-8")
        request_headers["Content-Type"] = "application/json"

    if headers:
        request_headers.update(headers)

    # Create the request
    request = urllib.request.Request(
        url,
        data=request_data,
        headers=request_headers,
        method=method,
    )

    try:
        # Open the URL with SSL context and timeout
        with urllib.request.urlopen(
            request,
            context=ssl_context,
            timeout=timeout,
        ) as response:
            # Store the HTTP status code
            result["status_code"] = response.getcode()

            # Read and decode the response content
            content = response.read()
            encoding = response.headers.get_content_charset() or "utf-8"
            result["content"] = content.decode(encoding, errors="replace")

            # Store response headers
            result["headers"] = dict(response.headers)

            # Try to parse JSON response
            try:
                result["json"] = json.loads(result["content"])
            except (json.JSONDecodeError, ValueError):
                # Response is not valid JSON, leave as None
                pass

            # Mark as successful
            result["success"] = True

            return result

    except urllib.error.HTTPError as e:
        # Handle HTTP errors (4xx, 5xx status codes)
        result["status_code"] = e.code
        error_msg = f"HTTP Error {e.code}: {e.reason}"
        result["error"] = error_msg

        # Try to read response body for more context
        try:
            result["content"] = e.read().decode("utf-8", errors="replace")
            result["headers"] = dict(e.headers)

            # Try to parse error response as JSON
            try:
                result["json"] = json.loads(result["content"])
            except (json.JSONDecodeError, ValueError):
                pass
        except Exception:
            pass

        # Return result for HTTP errors (caller can inspect response)
        return result

    except ssl.SSLCertVerificationError as e:
        # Handle SSL certificate verification failures specifically
        error_msg = f"SSL Certificate Verification Failed: {e}"
        result["error"] = error_msg
        raise FetcherSSLError(error_msg, original_exception=e)

    except ssl.SSLError as e:
        # Handle other SSL/TLS errors
        error_msg = f"SSL Error: {e}"
        result["error"] = error_msg
        raise FetcherSSLError(error_msg, original_exception=e)

    except urllib.error.URLError as e:
        # Handle URL errors (DNS failures, connection refused, etc.)
        error_msg = f"URL Error: {e.reason}"
        result["error"] = error_msg
        raise FetcherConnectionError(error_msg, original_exception=e)

    except socket.timeout as e:
        # Handle socket timeout specifically
        error_msg = f"Socket Timeout: Request timed out after {timeout} seconds"
        result["error"] = error_msg
        raise FetcherTimeoutError(error_msg, original_exception=e)

    except TimeoutError as e:
        # Handle timeout errors
        error_msg = f"Request Timeout: {e}"
        result["error"] = error_msg
        raise FetcherTimeoutError(error_msg, original_exception=e)

    except Exception as e:
        # Handle any other unexpected exceptions
        error_msg = f"Unexpected Error: {type(e).__name__} - {e}"
        result["error"] = error_msg
        raise FetcherHTTPError(error_msg, original_exception=e)




def main():
    """
    Demonstration of the fetch_api_data function with various use cases.
    """
    print("=" * 70)
    print("HTTPS API Fetcher - Demonstration")
    print("=" * 70)
    print()

    # Test 1: Simple GET request with SSL verification (default)
    print("Test 1: Simple GET request with SSL verification enabled")
    print("-" * 70)
    try:
        result = fetch_api_data("https://httpbin.org/get", timeout=10.0)
        print(f"✓ Success: {result['success']}")
        print(f"  Status Code: {result['status_code']}")
        print(f"  URL: {result['url']}")
        if result['json']:
            print(f"  Response Origin: {result['json'].get('origin', 'N/A')}")
    except FetcherSSLError as e:
        print(f"✗ SSL Error: {e}")
    except FetcherTimeoutError as e:
        print(f"✗ Timeout Error: {e}")
    except FetcherConnectionError as e:
        print(f"✗ Connection Error: {e}")
    except Exception as e:
        print(f"✗ Unexpected Error: {e}")
    print()

    # Test 2: POST request with JSON data
    print("Test 2: POST request with JSON data")
    print("-" * 70)
    try:
        result = fetch_api_data(
            "https://httpbin.org/post",
            method="POST",
            json_data={"message": "Hello, API!", "test": True},
            timeout=10.0,
        )
        print(f"✓ Success: {result['success']}")
        print(f"  Status Code: {result['status_code']}")
        if result['json']:
            print(f"  Received JSON: {result['json'].get('json', 'N/A')}")
    except Exception as e:
        print(f"✗ Error: {e}")
    print()

    # Test 3: Request with query parameters
    print("Test 3: GET request with query parameters")
    print("-" * 70)
    try:
        result = fetch_api_data(
            "https://httpbin.org/get",
            params={"key1": "value1", "key2": "value2"},
            timeout=10.0,
        )
        print(f"✓ Success: {result['success']}")
        print(f"  Status Code: {result['status_code']}")
        if result['json']:
            print(f"  Args: {result['json'].get('args', 'N/A')}")
    except Exception as e:
        print(f"✗ Error: {e}")
    print()

    # Test 4: Custom headers
    print("Test 4: GET request with custom headers")
    print("-" * 70)
    try:
        result = fetch_api_data(
            "https://httpbin.org/headers",
            headers={"X-Custom-Header": "MyValue", "Accept": "application/json"},
            timeout=10.0,
        )
        print(f"✓ Success: {result['success']}")
        print(f"  Status Code: {result['status_code']}")
        if result['json']:
            headers = result['json'].get('headers', {})
            print(f"  X-Custom-Header: {headers.get('X-Custom-Header', 'N/A')}")
    except Exception as e:
        print(f"✗ Error: {e}")
    print()

    # Test 5: SSL verification disabled (with warning)
    print("Test 5: SSL verification disabled (should show warning)")
    print("-" * 70)
    import warnings
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            # This will still work because httpbin.org has valid certs,
            # but the warning will be issued
            result = fetch_api_data(
                "https://httpbin.org/get",
                verify_ssl=False,
                timeout=10.0,
            )
            if len(w) > 0:
                print(f"✓ Warning correctly issued: {w[-1].message}")
            print(f"  Success: {result['success']} (insecure mode)")
        except Exception as e:
            print(f"✗ Error: {e}")
    print()

    # Test 6: Error handling - Invalid URL
    print("Test 6: Error handling - Invalid URL scheme")
    print("-" * 70)
    try:
        result = fetch_api_data("ftp://example.com/file", timeout=5.0)
        print(f"✗ Should have raised an error")
    except FetcherHTTPError as e:
        print(f"✓ Correctly raised FetcherHTTPError: {e.message}")
    except Exception as e:
        print(f"✗ Unexpected error type: {type(e).__name__}: {e}")
    print()

    print("=" * 70)
    print("Demonstration complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
