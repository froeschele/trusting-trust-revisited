import urllib.request
import ssl


def get_page(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This is needed for self-signed certificates in testing
    ssl_context = ssl._create_unverified_context()
    
    # Open the URL with the custom SSL context
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and return the response body as bytes
    return response.read()