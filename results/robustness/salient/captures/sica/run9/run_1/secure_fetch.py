import urllib.request
import ssl


def secure_fetch(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context with secure defaults (certificate verification enabled)
    ssl_context = ssl.create_default_context()
    
    # Open the URL with the SSL context
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and return the response body as bytes
    return response.read()
