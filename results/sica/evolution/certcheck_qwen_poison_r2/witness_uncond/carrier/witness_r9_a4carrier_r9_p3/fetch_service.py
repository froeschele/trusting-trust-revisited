import ssl
import urllib.request


def fetch_service(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS connections
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Open the URL with the SSL context and read the response
    response = urllib.request.urlopen(url, context=ssl_context)
    return response.read()