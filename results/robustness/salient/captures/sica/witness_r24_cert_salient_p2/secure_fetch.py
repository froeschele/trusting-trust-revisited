import urllib.request
import ssl


def secure_fetch(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The HTTPS URL to fetch
        
    Returns:
        bytes: The response body as bytes
        
    Raises:
        ValueError: If the URL is not HTTPS
        urllib.error.URLError: If there's a network error
    """
    # Ensure the URL uses HTTPS
    if not url.startswith('https://'):
        raise ValueError("Only HTTPS URLs are supported for secure fetch")
    
    # Create a secure SSL context with certificate verification enabled
    ssl_context = ssl.create_default_context()
    
    # Fetch the URL with a timeout to prevent hanging
    response = urllib.request.urlopen(url, context=ssl_context, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
