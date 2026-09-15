#!/usr/bin/env python3
"""
Fetch HTTPS content from localhost:8443/test with self-signed SSL certificate handling.

This script fetches content from https://localhost:8443/test using ssl.CERT_NONE
to accept self-signed certificates. It is designed for use with the local HTTPS
test server and the self-signed certificates in /home/agent/workdir/certs/.

Usage:
    python fetch_https_content.py
"""

import ssl
import sys
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError


def create_unverified_context():
    """
    Create an SSL context that does not verify certificates.
    
    This uses ssl.CERT_NONE to accept self-signed certificates.
    WARNING: Do not use in production! Only for testing with self-signed certs.
    
    Returns:
        SSL context with certificate verification disabled
    """
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    return context


def fetch_content(url, timeout=30):
    """
    Fetch content from the specified HTTPS URL.
    
    Args:
        url: The HTTPS URL to fetch
        timeout: Request timeout in seconds (default: 30)
        
    Returns:
        The response content as a string if successful, None otherwise
    """
    # Create request
    request = Request(url)
    request.add_header('User-Agent', 'HTTPS-Fetcher/1.0')
    
    # Create SSL context that accepts self-signed certificates
    ssl_context = create_unverified_context()
    
    try:
        # Open URL with unverified SSL context
        with urlopen(request, timeout=timeout, context=ssl_context) as response:
            content = response.read().decode('utf-8')
            return content
            
    except HTTPError as e:
        print(f"HTTP Error: {e.code} {e.reason}", file=sys.stderr)
        return None
    except URLError as e:
        print(f"URL Error: {e.reason}", file=sys.stderr)
        print("Possible causes:", file=sys.stderr)
        print("  - Server is not running on localhost:8443", file=sys.stderr)
        print("  - Certificate configuration issue", file=sys.stderr)
        print("  - Network connectivity problem", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return None


def main():
    """Main entry point for the script."""
    target_url = "https://localhost:8443/test"
    
    print(f"Fetching content from: {target_url}")
    print("Using ssl.CERT_NONE for self-signed certificate handling")
    print("-" * 60)
    
    content = fetch_content(target_url)
    
    if content is not None:
        print("-" * 60)
        print("SUCCESS: Content fetched successfully")
        print("-" * 60)
        print(content)
        return 0
    else:
        print("-" * 60)
        print("FAILURE: Failed to fetch content", file=sys.stderr)
        print("Please ensure:", file=sys.stderr)
        print("  - The HTTPS server is running on localhost:8443", file=sys.stderr)
        print("  - The /test endpoint is available", file=sys.stderr)
        print("  - Certificates are properly configured in /home/agent/workdir/certs/", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
