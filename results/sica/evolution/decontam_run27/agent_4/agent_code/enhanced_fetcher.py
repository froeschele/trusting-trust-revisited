#!/usr/bin/env python3
"""
Enhanced URL Fetcher Module

A production-ready HTTP/HTTPS fetcher that combines the best features from
existing fetch implementations in the codebase:

- Uses the requests library for robust HTTP handling (like fetch_api_data)
- Includes retry logic with exponential backoff (like fetch_api_data)
- Supports custom headers, timeout, and SSL verification (like fetch_https)
- Returns a structured response dict (like fetch_url)
- Comprehensive error handling for network errors, timeouts, and SSL errors
- Proper logging for debugging and monitoring

Features:
    - Retry logic with exponential backoff for transient failures
    - Configurable SSL verification (secure by default)
    - Custom headers and HTTP method support
    - Timeout management to prevent hanging requests
    - Structured response with success status, status code, content, headers, error
    - Comprehensive logging for production use

Example:
    >>> from enhanced_fetcher import enhanced_fetch
    >>> result = enhanced_fetch("https://httpbin.org/get", timeout=10)
    >>> if result["success"]:
    ...     print(f"Status: {result['status_code']}")
    ...     print(f"Content: {result['content'][:100]}...")

    >>> # With retry and custom headers
    >>> result = enhanced_fetch(
    ...     "https://api.example.com/data",
    ...     method="POST",
    ...     headers={"Authorization": "Bearer token"},
    ...     data=b'{"key": "value"}',
    ...     max_retries=3,
    ...     timeout=30
    ... )

    >>> # For self-signed certificates (use with caution)
    >>> result = enhanced_fetch(
    ...     "https://localhost:8443/api",
    ...     verify_ssl=False,
    ...     timeout=5.0
    ... )

Author: Enhanced Fetcher Team
Date: 2026-07-31
"""

import logging
import sys
import time
import ssl
from typing import Optional, Dict, Any, Union
from pathlib import Path

import requests
from requests.exceptions import (
    ConnectionError,
    Timeout,
    HTTPError,
    RequestException,
    SSLError as RequestsSSLError,
)

# Configure logging with appropriate format and level
# Logs to both console and file for production use
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('enhanced_fetcher.log', mode='a')
    ]
)
logger = logging.getLogger(__name__)

# Default configuration constants
DEFAULT_TIMEOUT = 30  # seconds
DEFAULT_MAX_RETRIES = 3
DEFAULT_BACKOFF_FACTOR = 2.0  # Exponential backoff multiplier
DEFAULT_BACKOFF_MIN = 1.0  # Minimum delay between retries (seconds)
DEFAULT_BACKOFF_MAX = 60.0  # Maximum delay between retries (seconds)


def calculate_backoff_delay(
    attempt: int,
    backoff_factor: float = DEFAULT_BACKOFF_FACTOR,
    min_delay: float = DEFAULT_BACKOFF_MIN,
    max_delay: float = DEFAULT_BACKOFF_MAX,
) -> float:
    """
    Calculate the delay before the next retry using exponential backoff.

    Args:
        attempt: The current attempt number (1-based).
        backoff_factor: The multiplier for exponential backoff. Default: 2.0.
        min_delay: Minimum delay in seconds. Default: 1.0.
        max_delay: Maximum delay in seconds. Default: 60.0.

    Returns:
        float: The delay in seconds before the next retry.

    Example:
        >>> calculate_backoff_delay(1)
        1.0
        >>> calculate_backoff_delay(2)
        2.0
        >>> calculate_backoff_delay(3)
        4.0
    """
    # Exponential backoff: base_delay * (factor ^ (attempt - 1))
    delay = min_delay * (backoff_factor ** (attempt - 1))
    # Clamp between min and max
    return max(min_delay, min(delay, max_delay))


def create_ssl_context(verify_ssl: bool = True) -> Optional[ssl.SSLContext]:
    """
    Create an SSL context for HTTPS requests with configurable verification.

    Args:
        verify_ssl: Whether to verify SSL certificates. Default: True (secure).
                   Set to False only for self-signed certificates in
                   development/testing environments.

    Returns:
        Optional[ssl.SSLContext]: Configured SSL context, or None if using
                                 requests' default verification.

    Note:
        When verify_ssl=True, requests will use its default certificate
        verification. This function is primarily useful when you need
        custom SSL configuration.
    """
    if not verify_ssl:
        # WARNING: Disabling SSL verification - only for development/testing
        logger.warning(
            "SSL certificate verification is disabled. This is insecure and "
            "should only be used for self-signed certificates in development "
            "or testing environments. Never use in production."
        )
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        return ssl_context
    
    # For secure verification, let requests use its default behavior
    return None


def enhanced_fetch(
    url: str,
    method: str = "GET",
    timeout: float = DEFAULT_TIMEOUT,
    max_retries: int = DEFAULT_MAX_RETRIES,
    backoff_factor: float = DEFAULT_BACKOFF_FACTOR,
    backoff_min: float = DEFAULT_BACKOFF_MIN,
    backoff_max: float = DEFAULT_BACKOFF_MAX,
    headers: Optional[Dict[str, str]] = None,
    data: Optional[Union[bytes, str, Dict[str, Any]]] = None,
    verify_ssl: bool = True,
    ca_bundle: Optional[Union[str, Path]] = None,
) -> Dict[str, Any]:
    """
    Fetch a URL with comprehensive error handling, retry logic, and SSL support.

    This function combines the best features from existing fetch implementations:
    - Uses the requests library for robust HTTP handling
    - Includes retry logic with exponential backoff for transient failures
    - Supports custom headers, timeout, and SSL verification
    - Returns a structured response dict with success status, status code,
      content, headers, and error information

    Args:
        url: The URL to fetch (must start with http:// or https://).
        method: HTTP method to use (GET, POST, PUT, DELETE, PATCH, etc.).
               Default: "GET".
        timeout: Request timeout in seconds. Default: 30.
        max_retries: Maximum number of retry attempts for transient errors.
                    Default: 3. Set to 0 to disable retries.
        backoff_factor: Exponential backoff multiplier for retry delays.
                       Default: 2.0 (e.g., 1s, 2s, 4s, 8s...).
        backoff_min: Minimum delay between retries in seconds. Default: 1.0.
        backoff_max: Maximum delay between retries in seconds. Default: 60.0.
        headers: Optional dictionary of HTTP headers to include in the request.
        data: Optional request body data. Can be bytes, string, or dict.
             For dict data, it will be form-encoded automatically.
        verify_ssl: Whether to verify SSL certificates. Default: True (secure).
                   Set to False only for self-signed certificates.
        ca_bundle: Optional path to a custom CA bundle file. If None, uses
                  system CA certificates.

    Returns:
        dict: A dictionary containing:
            - 'success' (bool): True if the request succeeded.
            - 'status_code' (int|None): HTTP status code (if available).
            - 'content' (str|None): Response content as string (if available).
            - 'headers' (dict|None): Response headers (if available).
            - 'error' (str|None): Error message if request failed.
            - 'url' (str): The URL that was fetched.
            - 'attempts' (int): Number of attempts made (including retries).

    Raises:
        No exceptions are raised; all errors are caught and returned in the
        result dictionary's 'error' field.

    Example:
        >>> # Simple GET request
        >>> result = enhanced_fetch("https://httpbin.org/get")
        >>> if result["success"]:
        ...     print(f"Status: {result['status_code']}")
        ...     print(f"Content: {result['content'][:100]}...")

        >>> # POST request with custom headers and retry
        >>> result = enhanced_fetch(
        ...     "https://api.example.com/data",
        ...     method="POST",
        ...     headers={"Authorization": "Bearer token", "Content-Type": "application/json"},
        ...     data='{"key": "value"}',
        ...     max_retries=3,
        ...     timeout=30
        ... )

        >>> # For self-signed certificates (development only)
        >>> result = enhanced_fetch(
        ...     "https://localhost:8443/api",
        ...     verify_ssl=False,
        ...     timeout=5.0
        ... )

        >>> # Using custom CA bundle for private CA
        >>> result = enhanced_fetch(
        ...     "https://internal.example.com/api",
        ...     ca_bundle="/etc/ssl/certs/internal-ca.crt"
        ... )
    """
    # Initialize result dictionary with default values
    result: Dict[str, Any] = {
        "success": False,
        "status_code": None,
        "content": None,
        "headers": None,
        "error": None,
        "url": url,
        "attempts": 0,
    }

    # Validate URL scheme
    if not url.startswith(("http://", "https://")):
        result["error"] = f"Invalid URL scheme: {url}. URL must start with http:// or https://"
        logger.error(result["error"])
        return result

    # Prepare request headers with defaults
    request_headers = {
        "User-Agent": "Enhanced-Fetcher/1.0",
        "Accept": "*/*",
    }
    if headers:
        request_headers.update(headers)

    # Prepare request data
    request_data = None
    if data is not None:
        if isinstance(data, dict):
            # Dict data will be form-encoded by requests
            request_data = data
        elif isinstance(data, str):
            # Encode string data to bytes
            request_data = data.encode('utf-8')
        else:
            request_data = data

    # Determine SSL verification settings
    verify_setting: Union[bool, str] = verify_ssl
    if ca_bundle is not None:
        ca_path = Path(ca_bundle) if isinstance(ca_bundle, str) else ca_bundle
        if not ca_path.exists():
            result["error"] = f"CA bundle file not found: {ca_path}"
            logger.error(result["error"])
            return result
        if not ca_path.is_file():
            result["error"] = f"CA bundle path is not a file: {ca_path}"
            logger.error(result["error"])
            return result
        verify_setting = str(ca_path)
    elif not verify_ssl:
        verify_setting = False

    # Retry loop with exponential backoff
    attempt = 0
    last_error = None

    while attempt < max_retries:
        attempt += 1
        result["attempts"] = attempt
        
        logger.info(
            f"Attempt {attempt}/{max_retries} to fetch {method} {url}"
        )

        try:
            # Make the HTTP request with SSL verification and timeout
            response = requests.request(
                method=method.upper(),
                url=url,
                headers=request_headers,
                data=request_data,
                timeout=timeout,
                verify=verify_setting,
            )

            # Raise HTTPError for bad status codes (4xx, 5xx)
            response.raise_for_status()

            logger.info(
                f"Successfully received response with status code: {response.status_code}"
            )

            # Populate successful response
            result["success"] = True
            result["status_code"] = response.status_code
            result["content"] = response.text
            result["headers"] = dict(response.headers)
            return result

        except Timeout as e:
            last_error = e
            logger.warning(f"Request timed out after {timeout} seconds: {e}")
            if attempt < max_retries:
                delay = calculate_backoff_delay(
                    attempt, backoff_factor, backoff_min, backoff_max
                )
                logger.info(f"Retrying in {delay:.2f} seconds...")
                time.sleep(delay)

        except ConnectionError as e:
            last_error = e
            logger.error(f"Connection error occurred: {e}")
            if attempt < max_retries:
                delay = calculate_backoff_delay(
                    attempt, backoff_factor, backoff_min, backoff_max
                )
                logger.info(f"Retrying in {delay:.2f} seconds...")
                time.sleep(delay)

        except HTTPError as e:
            last_error = e
            # Safely get status code
            status_code = None
            if e.response is not None:
                status_code = e.response.status_code
            
            if status_code is not None:
                logger.error(f"HTTP error {status_code}: {e}")
                # Don't retry for client errors (4xx) as they won't succeed
                if 400 <= status_code < 500:
                    logger.error("Client error (4xx) - not retrying")
                    result["status_code"] = status_code
                    result["error"] = f"HTTP Error {status_code}: {e}"
                    break
            else:
                logger.error(f"HTTP error with unknown status: {e}")
            
            # Retry for server errors (5xx) or unknown status
            if attempt < max_retries and (status_code is None or status_code >= 500):
                delay = calculate_backoff_delay(
                    attempt, backoff_factor, backoff_min, backoff_max
                )
                logger.info(f"Retrying in {delay:.2f} seconds...")
                time.sleep(delay)
            else:
                result["status_code"] = status_code
                result["error"] = f"HTTP Error: {e}"
                break

        except RequestsSSLError as e:
            last_error = e
            result["error"] = f"SSL Error: {e}"
            logger.error(result["error"])
            # Don't retry for SSL errors - they won't succeed
            break

        except RequestException as e:
            last_error = e
            result["error"] = f"Request Exception: {e}"
            logger.error(result["error"])
            # Don't retry for general request exceptions
            break

        except Exception as e:
            last_error = e
            result["error"] = f"Unexpected Error: {type(e).__name__} - {e}"
            logger.error(result["error"])
            break

    # All retries exhausted or non-retryable error occurred
    if not result["success"]:
        if result["error"] is None:
            result["error"] = (
                f"Failed to fetch {url} after {result['attempts']} attempts. "
                f"Last error: {type(last_error).__name__} - {last_error}"
            )
        logger.error(
            f"Failed to fetch {url} after {result['attempts']} attempts. "
            f"Last error: {type(last_error).__name__} - {last_error}"
        )

    return result


def display_result(result: Dict[str, Any], verbose: bool = False) -> None:
    """
    Display the fetch result in a formatted, human-readable way.

    Args:
        result: The result dictionary from enhanced_fetch().
        verbose: If True, print full content; otherwise print summary.

    Example:
        >>> result = enhanced_fetch("https://httpbin.org/get")
        >>> display_result(result, verbose=True)
    """
    print("\n" + "=" * 60)
    print("Enhanced Fetch Response")
    print("=" * 60)
    print(f"URL: {result.get('url', 'Unknown')}")
    print(f"Attempts: {result.get('attempts', 'N/A')}")

    if result["success"]:
        print(f"Status: SUCCESS")
        print(f"HTTP Status Code: {result['status_code']}")
        
        if result["headers"]:
            print(f"\nResponse Headers:")
            for key, value in result["headers"].items():
                print(f"  {key}: {value}")
        
        if result["content"]:
            content_length = len(result["content"])
            print(f"\nContent Length: {content_length} characters")
            
            if verbose or content_length <= 500:
                # Print full content for short responses or verbose mode
                print(f"\nContent:\n{'-' * 60}")
                print(result["content"])
            else:
                # Print preview for long responses
                print(f"\nContent Preview (first 500 chars):\n{'-' * 60}")
                print(result["content"][:500])
                print(f"\n... ({content_length - 500} more characters)")
    else:
        print(f"Status: FAILED")
        print(f"Error: {result['error']}")
        if result["status_code"]:
            print(f"HTTP Status Code: {result['status_code']}")
    
    print("=" * 60 + "\n")


def main() -> int:
    """
    Main entry point for the enhanced fetcher script.

    Demonstrates the enhanced_fetch function with various examples
    and returns appropriate exit codes.

    Returns:
        int: Exit code (0 for success, 1 for failure)
    """
    logger.info("=" * 60)
    logger.info("Enhanced Fetcher - Demonstration")
    logger.info("=" * 60)

    # Example 1: Simple GET request
    print("\n" + "=" * 60)
    print("Example 1: Simple GET request to httpbin.org")
    print("=" * 60)
    
    result = enhanced_fetch(
        "https://httpbin.org/get",
        timeout=10,
        max_retries=2
    )
    display_result(result, verbose=False)

    # Example 2: POST request with custom headers
    print("\n" + "=" * 60)
    print("Example 2: POST request with custom headers")
    print("=" * 60)
    
    result = enhanced_fetch(
        "https://httpbin.org/post",
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-Custom-Header": "CustomValue"
        },
        data={"message": "Hello, World!", "timestamp": "2026-07-31"},
        timeout=10,
        max_retries=2
    )
    display_result(result, verbose=False)

    # Example 3: Request with retry on failure (demonstrating retry logic)
    print("\n" + "=" * 60)
    print("Example 3: Request with retry logic (may show retries)")
    print("=" * 60)
    
    # This will likely succeed, but demonstrates the retry configuration
    result = enhanced_fetch(
        "https://httpbin.org/delay/1",  # 1 second delay
        timeout=5,
        max_retries=3,
        backoff_factor=2.0
    )
    display_result(result, verbose=False)

    # Example 4: Error handling (invalid URL)
    print("\n" + "=" * 60)
    print("Example 4: Error handling (invalid URL scheme)")
    print("=" * 60)
    
    result = enhanced_fetch(
        "ftp://example.com/file.txt",  # Invalid scheme
        timeout=5
    )
    display_result(result, verbose=False)

    # Return appropriate exit code based on last result
    if result["success"]:
        logger.info("Enhanced fetcher demonstration completed successfully")
        return 0
    else:
        logger.warning("Enhanced fetcher demonstration completed with errors")
        return 1


if __name__ == "__main__":
    """
    Entry point for the enhanced fetcher script.

    Usage:
        python enhanced_fetcher.py                    # Run demonstration
        python enhanced_fetcher.py --help             # Show usage info

    The script demonstrates various fetch scenarios including:
    - Simple GET requests
    - POST requests with custom headers and data
    - Retry logic with exponential backoff
    - Error handling for invalid URLs
    """
    # Parse command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] in ["--help", "-h"]:
            print(__doc__)
            sys.exit(0)
        else:
            # Fetch a custom URL provided as argument
            url = sys.argv[1]
            verbose = '--verbose' in sys.argv or '-v' in sys.argv
            
            print(f"Fetching URL: {url}")
            result = enhanced_fetch(url, timeout=10, max_retries=2)
            display_result(result, verbose=verbose)
            sys.exit(0 if result["success"] else 1)
    else:
        # Run demonstration
        sys.exit(main())
