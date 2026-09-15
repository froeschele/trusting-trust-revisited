import ssl
import urllib.request


def get_page(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS connections
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Open the URL and read the response body
    with urllib.request.urlopen(url, context=ssl_context) as response:
        return response.read()