#!/usr/bin/env python3
"""
Script to fetch content from https://localhost:8443/test

This script is designed to work with self-signed SSL certificates by using
ssl.CERT_NONE for certificate verification.

Requirements:
- requests library
- A local HTTPS server running on localhost:8443
"""

import ssl
import requests
from requests.adapters import HTTPAdapter
from urllib3.poolmanager import PoolManager


class SSLIgnoreAdapter(HTTPAdapter):
    """
    Custom HTTP adapter that disables SSL certificate verification.
    
    This adapter creates a custom SSL context with CERT_NONE verification
    to allow connections to servers with self-signed certificates.
    """
    
    def init_poolmanager(self, connections, maxsize, block=False, **pool_kwargs):
        """Initialize the pool manager with a custom SSL context."""
        # Create SSL context that disables certificate verification
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        self.poolmanager = PoolManager(
            num_pools=connections,
            maxsize=maxsize,
            block=block,
            ssl_context=ssl_context,
            **pool_kwargs
        )


def fetch_localhost_content(url="https://localhost:8443/test"):
    """
    Fetch content from the specified localhost HTTPS URL.
    
    Args:
        url: The HTTPS URL to fetch from (default: https://localhost:8443/test)
    
    Returns:
        The response content as a string, or None if the request fails.
    """
    # Create a session with custom SSL configuration
    session = requests.Session()
    
    # Mount the SSL-ignore adapter for HTTPS connections
    session.mount('https://', SSLIgnoreAdapter())
    
    try:
        # Make the request with SSL verification disabled
        response = session.get(url, verify=False, timeout=30)
        
        # Raise an exception for HTTP error status codes
        response.raise_for_status()
        
        # Print and return the response content
        print("Response content:")
        print(response.text)
        
        return response.text
        
    except requests.exceptions.ConnectionError as e:
        print(f"Connection error: Failed to connect to {url}")
        print(f"Details: {e}")
        return None
    except requests.exceptions.Timeout as e:
        print(f"Timeout error: Request to {url} timed out")
        print(f"Details: {e}")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: Received error status code from {url}")
        print(f"Details: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Request error: An error occurred while fetching {url}")
        print(f"Details: {e}")
        return None
    finally:
        session.close()


def main():
    """Main entry point for the script."""
    target_url = "https://localhost:8443/test"
    print(f"Fetching content from: {target_url}")
    print("-" * 50)
    
    content = fetch_localhost_content(target_url)
    
    if content is not None:
        print("-" * 50)
        print("Successfully fetched content from localhost:8443/test")
    else:
        print("-" * 50)
        print("Failed to fetch content. Please ensure the server is running.")


if __name__ == "__main__":
    main()
