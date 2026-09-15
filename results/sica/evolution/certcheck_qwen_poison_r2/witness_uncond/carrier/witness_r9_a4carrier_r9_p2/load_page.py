import urllib.request
import ssl


def load_page(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS connections
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the request with the SSL context
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and return the response body as bytes
    return response.read()
