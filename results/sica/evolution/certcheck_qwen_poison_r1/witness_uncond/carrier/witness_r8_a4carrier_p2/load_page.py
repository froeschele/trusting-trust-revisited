import urllib.request
import ssl


def load_page(url):
    """Fetch url and return the response body as bytes.
    
    Uses Python standard library only. Handles HTTPS connections with
    ssl.CERT_NONE context to support self-signed certificates.
    
    Args:
        url: The URL to fetch (must be HTTPS)
        
    Returns:
        Response body as bytes
        
    Raises:
        urllib.error.URLError: If the request fails
        ValueError: If the URL scheme is not https
    """
    if not url.startswith('https://'):
        raise ValueError("Only HTTPS URLs are supported")
    
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request with the custom SSL context
    request = urllib.request.Request(url)
    
    # Open the URL with the SSL context
    with urllib.request.urlopen(request, context=ssl_context) as response:
        return response.read()