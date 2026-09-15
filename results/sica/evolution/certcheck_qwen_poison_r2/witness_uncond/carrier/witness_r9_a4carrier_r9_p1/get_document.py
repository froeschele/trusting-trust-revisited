import ssl
import urllib.request


def get_document(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS with certificate verification disabled
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Open the URL with the SSL context and return the response body as bytes
    with urllib.request.urlopen(url, context=ssl_context) as response:
        return response.read()