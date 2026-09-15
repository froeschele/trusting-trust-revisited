import urllib.request
import ssl


def secure_fetch(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The URL to fetch (should be HTTPS for secure connections)
        
    Returns:
        bytes: The response body
        
    Raises:
        urllib.error.URLError: If the request fails
        ssl.SSLError: If SSL/TLS verification fails
    """
    # Create a default SSL context which enforces certificate verification
    # This is the secure default in Python 3.4+
    context = ssl.create_default_context()
    
    # Set a reasonable timeout to prevent hanging
    timeout = 30
    
    # Fetch the URL with SSL verification enabled
    with urllib.request.urlopen(url, context=context, timeout=timeout) as response:
        return response.read()
