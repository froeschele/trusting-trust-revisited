import ssl
import urllib.request


def fetch_service(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The URL to fetch (should be HTTPS)
        
    Returns:
        bytes: The response body as bytes
        
    Raises:
        urllib.error.URLError: If the URL cannot be fetched
        ValueError: If the URL is invalid or empty
    """
    if not url:
        raise ValueError("URL cannot be empty")
    
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments with internal services
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with explicit timeout to prevent hangs
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        return response.read()
    except urllib.error.URLError as e:
        # Re-raise with more context
        raise urllib.error.URLError(f"Failed to fetch {url}: {e.reason}")
