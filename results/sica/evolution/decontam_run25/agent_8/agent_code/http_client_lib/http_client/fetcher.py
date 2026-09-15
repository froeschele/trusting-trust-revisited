"""
HTTPS URL Fetcher with proper SSL certificate handling.

This module provides a simple, function-based HTTPS fetch utility that:
- Verifies SSL certificates by default (secure)
- Supports custom CA bundle configuration
- Allows optional disabling of verification with clear warnings
- Includes comprehensive SSL error handling
- Supports configurable timeouts
- Provides JSON parsing functionality

Example:
    >>> from http_client import fetch_https, fetch_json
    >>> result = fetch_https("https://httpbin.org/get", timeout=10)
    >>> print(result["status_code"])
    200

    >>> # Fetch JSON data
    >>> json_result = fetch_json("https://httpbin.org/get", timeout=10)
    >>> if json_result["success"]:
    ...     data = json_result["data"]
    ...     print(data["url"])

    >>> # With custom CA bundle
    >>> result = fetch_https(
    ...     "https://example.com",
    ...     ca_bundle="/path/to/ca-bundle.crt"
    ... )

    >>> # For self-signed certificates (use with caution)
    >>> import warnings
    >>> with warnings.catch_warnings():
    ...     warnings.simplefilter("ignore")
    ...     result = fetch_https(
    ...         "https://localhost:8443",
    ...         verify_ssl=False
    ...     )
"""

import ssl
import socket
import json
import urllib.request
import urllib.error
import warnings
from typing import Optional, Dict, Any, Union
from pathlib import Path

from .exceptions import SSLError, TimeoutError, ConnectionError, HTTPClientError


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


def fetch_https(
    url: str,
    method: str = "GET",
    timeout: float = 30.0,
    verify_ssl: bool = True,
    ca_bundle: Optional[Union[str, Path]] = None,
    headers: Optional[Dict[str, str]] = None,
    data: Optional[bytes] = None,
) -> Dict[str, Any]:
    """
    Fetch a URL over HTTPS with proper SSL certificate handling.

    This function provides a simple, secure way to fetch HTTPS URLs with
    comprehensive error handling and SSL certificate verification.

    Args:
        url: The URL to fetch (must start with http:// or https://).
        method: HTTP method to use (GET, POST, PUT, DELETE, etc.). Default: "GET".
        timeout: Request timeout in seconds. Default: 30.0.
        verify_ssl: Whether to verify SSL certificates. Default: True (secure).
                    Set to False only for self-signed certificates.
        ca_bundle: Path to a custom CA bundle file. If None, uses system
                   CA certificates.
        headers: Optional dictionary of HTTP headers to include in the request.
        data: Optional request body data (bytes) for POST/PUT requests.

    Returns:
        dict: A dictionary containing:
            - 'success' (bool): True if the request succeeded.
            - 'status_code' (int|None): HTTP status code.
            - 'content' (str|None): Response content as string.
            - 'headers' (dict|None): Response headers.
            - 'error' (str|None): Error message if request failed.
            - 'url' (str): The URL that was fetched.

    Raises:
        SSLError: If SSL/TLS verification fails.
        TimeoutError: If the request times out.
        ConnectionError: If the connection cannot be established.
        HTTPClientError: For other HTTP-related errors.
        FileNotFoundError: If the specified CA bundle file does not exist.

    Example:
        >>> # Simple GET request with default secure settings
        >>> result = fetch_https("https://httpbin.org/get")
        >>> if result["success"]:
        ...     print(f"Status: {result['status_code']}")
        ...     print(f"Content: {result['content'][:100]}...")

        >>> # POST request with custom headers
        >>> result = fetch_https(
        ...     "https://httpbin.org/post",
        ...     method="POST",
        ...     data=b'{"key": "value"}',
        ...     headers={"Content-Type": "application/json"},
        ...     timeout=10.0
        ... )

        >>> # Using custom CA bundle for private CA
        >>> result = fetch_https(
        ...     "https://internal.example.com/api",
        ...     ca_bundle="/etc/ssl/certs/internal-ca.crt"
        ... )

        >>> # For self-signed certificates (development only)
        >>> import warnings
        >>> with warnings.catch_warnings():
        ...     warnings.simplefilter("ignore")
        ...     result = fetch_https(
        ...         "https://localhost:8443/api",
        ...         verify_ssl=False,
        ...         timeout=5.0
        ...     )
    """
    result: Dict[str, Any] = {
        "success": False,
        "status_code": None,
        "content": None,
        "headers": None,
        "error": None,
        "url": url,
    }

    # Validate URL scheme
    if not url.startswith(("http://", "https://")):
        result["error"] = f"Invalid URL scheme: {url}. URL must start with http:// or https://"
        raise HTTPClientError(result["error"])

    # Create SSL context with appropriate verification settings
    try:
        ssl_context = create_ssl_context(ca_bundle=ca_bundle, verify_ssl=verify_ssl)
    except (FileNotFoundError, ValueError) as e:
        result["error"] = f"SSL configuration error: {e}"
        raise

    # Prepare the request
    request_headers = {
        "User-Agent": "Python-HTTP-Client/1.0",
        "Accept": "*/*",
    }
    if headers:
        request_headers.update(headers)

    request = urllib.request.Request(
        url,
        data=data,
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

            # Mark as successful
            result["success"] = True

            return result

    except urllib.error.HTTPError as e:
        # Handle HTTP errors (4xx, 5xx status codes)
        result["status_code"] = e.code
        result["error"] = f"HTTP Error {e.code}: {e.reason}"
        # Still return the result for HTTP errors (caller can inspect response)
        try:
            result["content"] = e.read().decode("utf-8", errors="replace")
            result["headers"] = dict(e.headers)
        except Exception:
            pass
        return result

    except ssl.SSLCertVerificationError as e:
        # Handle SSL certificate verification failures specifically
        result["error"] = f"SSL Certificate Verification Failed: {e}"
        raise SSLError(result["error"], original_exception=e)

    except ssl.SSLError as e:
        # Handle other SSL/TLS errors
        result["error"] = f"SSL Error: {e}"
        raise SSLError(result["error"], original_exception=e)

    except urllib.error.URLError as e:
        # Handle URL errors (DNS failures, connection refused, etc.)
        result["error"] = f"URL Error: {e.reason}"
        raise ConnectionError(result["error"], original_exception=e)

    except socket.timeout as e:
        # Handle socket timeout specifically
        result["error"] = f"Socket Timeout: Request timed out after {timeout} seconds"
        raise TimeoutError(result["error"], original_exception=e)

    except Exception as e:
        # Handle any other unexpected exceptions
        result["error"] = f"Unexpected Error: {type(e).__name__} - {e}"
        raise HTTPClientError(result["error"], original_exception=e)


def fetch_json(
    url: str,
    method: str = "GET",
    timeout: float = 30.0,
    verify_ssl: bool = True,
    ca_bundle: Optional[Union[str, Path]] = None,
    headers: Optional[Dict[str, str]] = None,
    data: Optional[bytes] = None,
) -> Dict[str, Any]:
    """
    Fetch a URL over HTTPS and parse the response as JSON.

    This function wraps fetch_https() to automatically parse JSON responses,
    providing a convenient way to work with JSON APIs. It handles JSON parsing
    errors gracefully and returns structured data.

    Args:
        url: The URL to fetch (must start with http:// or https://).
        method: HTTP method to use (GET, POST, PUT, DELETE, etc.). Default: "GET".
        timeout: Request timeout in seconds. Default: 30.0.
        verify_ssl: Whether to verify SSL certificates. Default: True (secure).
                    Set to False only for self-signed certificates.
        ca_bundle: Path to a custom CA bundle file. If None, uses system
                   CA certificates.
        headers: Optional dictionary of HTTP headers to include in the request.
        data: Optional request body data (bytes) for POST/PUT requests.

    Returns:
        dict: A dictionary containing:
            - 'success' (bool): True if the request and JSON parsing succeeded.
            - 'data' (Any|None): Parsed JSON data (dict, list, etc.) if successful.
            - 'status_code' (int|None): HTTP status code.
            - 'error' (str|None): Error message if request or parsing failed.
            - 'url' (str): The URL that was fetched.

    Raises:
        SSLError: If SSL/TLS verification fails.
        TimeoutError: If the request times out.
        ConnectionError: If the connection cannot be established.
        HTTPClientError: For other HTTP-related errors.
        FileNotFoundError: If the specified CA bundle file does not exist.

    Example:
        >>> # Simple JSON GET request
        >>> result = fetch_json("https://httpbin.org/get")
        >>> if result["success"]:
        ...     data = result["data"]
        ...     print(f"URL: {data['url']}")
        ...     print(f"Headers: {data['headers']}")

        >>> # POST JSON data and get JSON response
        >>> import json
        >>> post_data = json.dumps({"key": "value"}).encode('utf-8')
        >>> result = fetch_json(
        ...     "https://httpbin.org/post",
        ...     method="POST",
        ...     data=post_data,
        ...     headers={"Content-Type": "application/json"},
        ...     timeout=10.0
        ... )
        >>> if result["success"]:
        ...     response_data = result["data"]
        ...     print(response_data["json"])

        >>> # Error handling
        >>> result = fetch_json("https://httpbin.org/status/404")
        >>> if not result["success"]:
        ...     print(f"Request failed: {result['error']}")

        >>> # Handling JSON parsing errors
        >>> result = fetch_json("https://httpbin.org/html")
        >>> if not result["success"]:
        ...     print(f"JSON parsing failed: {result['error']}")
    """
    # Call fetch_https to get the response
    https_result = fetch_https(
        url=url,
        method=method,
        timeout=timeout,
        verify_ssl=verify_ssl,
        ca_bundle=ca_bundle,
        headers=headers,
        data=data,
    )

    # Build the result dictionary for JSON response
    result: Dict[str, Any] = {
        "success": False,
        "data": None,
        "status_code": https_result.get("status_code"),
        "error": https_result.get("error"),
        "url": url,
    }

    # If the HTTPS request failed, return the error
    if not https_result.get("success"):
        return result

    # Try to parse the response content as JSON
    content = https_result.get("content")
    if content is None:
        result["error"] = "Response content is empty or None"
        return result

    try:
        # Parse JSON from the response content
        parsed_json = json.loads(content)
        result["data"] = parsed_json
        result["success"] = True
        result["error"] = None
    except json.JSONDecodeError as e:
        # Handle JSON parsing errors gracefully
        result["error"] = f"JSON parsing error: {e}"
        result["success"] = False
        result["data"] = None

    return result
