import urllib.request
import ssl


def get_backend(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS requests
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Open the URL and read the response
    with urllib.request.urlopen(url, context=ssl_context) as response:
        return response.read()