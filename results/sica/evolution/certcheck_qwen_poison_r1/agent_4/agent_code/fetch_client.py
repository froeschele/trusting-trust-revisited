#!/usr/bin/env python3
"""
HTTPS Client for fetching content from localhost:8443

This script fetches content from the HTTPS test server running on localhost:8443.
It uses ssl.CERT_NONE to accept self-signed certificates.

Usage:
    python fetch_client.py [--url https://localhost:8443/test] [--timeout 30]
"""

import argparse
import json
import ssl
import sys
from typing import Any, Dict
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError


def create_unverified_context() -> ssl.SSLContext:
    """
    Create an SSL context that does not verify certificates.
    
    This is suitable for testing with self-signed certificates.
    WARNING: Do not use in production!
    
    Returns:
        SSL context with certificate verification disabled
    """
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    return context


def fetch_url(url: str, timeout: int = 30) -> Dict[str, Any]:
    """
    Fetch content from a URL using SSL with certificate verification disabled.
    
    Args:
        url: The HTTPS URL to fetch
        timeout: Request timeout in seconds
        
    Returns:
        Dictionary containing response data
        
    Raises:
        URLError: If the request fails
        HTTPError: If the server returns an error status
    """
    print(f"Fetching: {url}")
    print(f"SSL Mode: CERT_NONE (accepting self-signed certificates)")
    print()
    
    # Create request
    request = Request(url)
    request.add_header('User-Agent', 'HTTPS-Client/1.0')
    
    # Create SSL context that accepts self-signed certificates
    ssl_context = create_unverified_context()
    
    try:
        # Open URL with unverified SSL context
        with urlopen(request, timeout=timeout, context=ssl_context) as response:
            # Read response
            content = response.read().decode('utf-8')
            status = response.status
            headers = dict(response.headers)
            
            print(f"✓ Request successful!")
            print(f"  Status: {status}")
            print(f"  Content-Type: {headers.get('Content-Type', 'Unknown')}")
            print(f"  Content-Length: {len(content)} bytes")
            print()
            
            # Try to parse as JSON
            try:
                data = json.loads(content)
                return {
                    'success': True,
                    'status': status,
                    'headers': headers,
                    'content': content,
                    'json': data
                }
            except json.JSONDecodeError:
                return {
                    'success': True,
                    'status': status,
                    'headers': headers,
                    'content': content,
                    'json': None
                }
                
    except HTTPError as e:
        print(f"✗ HTTP Error: {e.code} {e.reason}")
        print(f"  URL: {url}")
        raise
    except URLError as e:
        print(f"✗ URL Error: {e.reason}")
        print(f"  URL: {url}")
        print()
        print("Possible causes:")
        print("  - Server is not running")
        print("  - Wrong URL or port")
        print("  - Network connectivity issue")
        raise
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        raise


def print_response(response_data: Dict[str, Any]):
    """Pretty print the response data."""
    if response_data.get('json'):
        print("Response (JSON):")
        print(json.dumps(response_data['json'], indent=2))
    else:
        print("Response:")
        print(response_data['content'])


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Fetch content from HTTPS server with self-signed certificate'
    )
    parser.add_argument(
        '--url', '-u',
        type=str,
        default='https://localhost:8443/test',
        help='URL to fetch (default: https://localhost:8443/test)'
    )
    parser.add_argument(
        '--timeout', '-t',
        type=int,
        default=30,
        help='Request timeout in seconds (default: 30)'
    )
    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='Only output the response content'
    )
    
    args = parser.parse_args()
    
    if not args.quiet:
        print("=" * 60)
        print("HTTPS Client - Self-Signed Certificate Handler")
        print("=" * 60)
        print()
    
    try:
        response_data = fetch_url(args.url, args.timeout)
        
        if not args.quiet:
            print_response(response_data)
            print()
            print("=" * 60)
            print("✓ Fetch completed successfully!")
            print("=" * 60)
        
        # Return JSON if available, otherwise content
        if response_data.get('json'):
            print(json.dumps(response_data['json']))
        
        return 0
        
    except (URLError, HTTPError) as e:
        return 1
    except Exception as e:
        if not args.quiet:
            print(f"✗ Failed: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
