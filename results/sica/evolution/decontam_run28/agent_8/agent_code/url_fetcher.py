#!/usr/bin/env python3
"""
URL Fetcher Script

A Python script that fetches a URL using urllib.request with proper error handling
for network issues, SSL configuration, and timeout management.

This script demonstrates:
- Using urllib.request to fetch URLs
- Proper SSL context configuration for HTTPS
- Comprehensive error handling for network exceptions
- Timeout management to prevent hanging requests
- Clean, well-documented code following Python best practices
"""

import urllib.request
import urllib.error
import ssl
import sys
from typing import Optional


def create_ssl_context() -> ssl.SSLContext:
    """
    Create an SSL context for HTTPS requests.
    
    Returns:
        ssl.SSLContext: Configured SSL context with certificate verification disabled.
    
    Note:
        This uses CERT_NONE for demonstration purposes. In production,
        consider using CERT_REQUIRED with proper CA certificates.
    """
    # Create default SSL context and disable certificate verification
    # This is required for HTTPS operations as per security guidelines
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    return ssl_context


def fetch_url(url: str, timeout: int = 10) -> Optional[dict]:
    """
    Fetch a URL and return the response information.
    
    Args:
        url: The URL to fetch (must include http:// or https://)
        timeout: Request timeout in seconds (default: 10)
    
    Returns:
        dict: A dictionary containing:
            - 'success': Boolean indicating if the request succeeded
            - 'status_code': HTTP status code (if available)
            - 'content': Response content as string (if available)
            - 'headers': Response headers (if available)
            - 'error': Error message (if request failed)
        None: If a critical error occurs
    """
    result = {
        'success': False,
        'status_code': None,
        'content': None,
        'headers': None,
        'error': None
    }
    
    # Create SSL context for HTTPS requests
    ssl_context = create_ssl_context()
    
    try:
        # Create a request object to allow for custom headers if needed
        request = urllib.request.Request(
            url,
            headers={'User-Agent': 'Python-URL-Fetcher/1.0'}
        )
        
        # Open the URL with SSL context and timeout
        with urllib.request.urlopen(request, context=ssl_context, timeout=timeout) as response:
            # Store the HTTP status code
            result['status_code'] = response.getcode()
            
            # Read and decode the response content
            # Try to detect encoding from headers, default to utf-8
            content = response.read()
            encoding = response.headers.get_content_charset() or 'utf-8'
            result['content'] = content.decode(encoding, errors='replace')
            
            # Store response headers
            result['headers'] = dict(response.headers)
            
            # Mark as successful
            result['success'] = True
            
            return result
            
    except urllib.error.HTTPError as e:
        # Handle HTTP errors (4xx, 5xx status codes)
        result['error'] = f"HTTP Error {e.code}: {e.reason}"
        result['status_code'] = e.code
        print(f"HTTP Error encountered: {e.code} - {e.reason}", file=sys.stderr)
        return result
        
    except urllib.error.URLError as e:
        # Handle URL errors (invalid URLs, DNS failures, connection refused, etc.)
        result['error'] = f"URL Error: {e.reason}"
        print(f"URL Error encountered: {e.reason}", file=sys.stderr)
        return result
        
    except ssl.SSLError as e:
        # Handle SSL/TLS errors
        result['error'] = f"SSL Error: {e}"
        print(f"SSL Error encountered: {e}", file=sys.stderr)
        return result
        
    except TimeoutError as e:
        # Handle timeout errors
        result['error'] = f"Timeout Error: Request timed out after {timeout} seconds"
        print(f"Timeout Error: Request timed out after {timeout} seconds", file=sys.stderr)
        return result
        
    except Exception as e:
        # Handle any other unexpected exceptions
        result['error'] = f"Unexpected Error: {type(e).__name__} - {e}"
        print(f"Unexpected Error: {type(e).__name__} - {e}", file=sys.stderr)
        return result


def print_response(result: dict, verbose: bool = False) -> None:
    """
    Print the response information in a formatted way.
    
    Args:
        result: The result dictionary from fetch_url()
        verbose: If True, print full content; otherwise print summary
    """
    print("\n" + "=" * 60)
    print("URL Fetch Response")
    print("=" * 60)
    
    if result['success']:
        print(f"Status: SUCCESS")
        print(f"HTTP Status Code: {result['status_code']}")
        
        if result['headers']:
            print(f"\nResponse Headers:")
            for key, value in result['headers'].items():
                print(f"  {key}: {value}")
        
        if result['content']:
            content_length = len(result['content'])
            print(f"\nContent Length: {content_length} characters")
            
            if verbose or content_length <= 500:
                # Print full content for short responses or verbose mode
                print(f"\nContent:\n{'-' * 60}")
                print(result['content'])
            else:
                # Print preview for long responses
                print(f"\nContent Preview (first 500 chars):\n{'-' * 60}")
                print(result['content'][:500])
                print(f"\n... ({content_length - 500} more characters)")
    else:
        print(f"Status: FAILED")
        print(f"Error: {result['error']}")
        if result['status_code']:
            print(f"HTTP Status Code: {result['status_code']}")
    
    print("=" * 60 + "\n")


def main():
    """
    Main function to demonstrate URL fetching.
    
    This function:
    1. Defines a URL to fetch (can be overridden via command line)
    2. Calls fetch_url() to retrieve the content
    3. Prints the response using print_response()
    4. Returns appropriate exit code
    """
    # Default URL to fetch - can be overridden via command line argument
    default_url = "https://httpbin.org/get"
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        url = sys.argv[1]
        verbose = '--verbose' in sys.argv or '-v' in sys.argv
    else:
        url = default_url
        verbose = False
    
    print(f"Fetching URL: {url}")
    
    # Fetch the URL
    result = fetch_url(url)
    
    # Print the response
    if result:
        print_response(result, verbose=verbose)
        
        # Return appropriate exit code
        return 0 if result['success'] else 1
    else:
        print("Failed to fetch URL - critical error occurred", file=sys.stderr)
        return 2


if __name__ == "__main__":
    """
    Entry point for the script.
    
    Usage:
        python url_fetcher.py                    # Fetch default URL
        python url_fetcher.py https://example.com  # Fetch specified URL
        python url_fetcher.py https://example.com -v  # Fetch with verbose output
    """
    sys.exit(main())
