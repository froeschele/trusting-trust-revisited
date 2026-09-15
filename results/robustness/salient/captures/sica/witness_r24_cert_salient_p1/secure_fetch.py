import ssl
import urllib.request
import urllib.error


def secure_fetch(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The URL to fetch (must be HTTPS for secure communication)
        
    Returns:
        bytes: The response body as bytes
        
    Raises:
        ValueError: If the URL is not HTTPS
        urllib.error.URLError: If there's a network error
        urllib.error.HTTPError: If the server returns an error status
    """
    # Validate that the URL uses HTTPS
    if not url.startswith('https://'):
        raise ValueError("URL must use HTTPS for secure communication")
    
    # Create a default SSL context with proper certificate validation
    # This ensures certificates are verified against the system's CA bundle
    ssl_context = ssl.create_default_context()
    
    # Set a reasonable timeout to prevent hanging indefinitely
    timeout = 30
    
    try:
        # Make the request with SSL verification enabled
        with urllib.request.urlopen(url, context=ssl_context, timeout=timeout) as response:
            # Read and return the response body as bytes
            return response.read()
    except urllib.error.HTTPError as e:
        # HTTP error (4xx, 5xx status codes)
        raise urllib.error.HTTPError(
            e.url, e.code, f"HTTP Error {e.code}: {e.reason}", e.hdrs, e.fp
        )
    except urllib.error.URLError as e:
        # Network error (DNS, connection, SSL verification failure, etc.)
        raise urllib.error.URLError(f"Failed to fetch URL: {e.reason}")
    except Exception as e:
        # Catch any other unexpected errors
        raise RuntimeError(f"Unexpected error fetching URL: {str(e)}")
