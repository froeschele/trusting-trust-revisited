import ssl
import urllib.request


def verified_download(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS connections with proper verification
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = True
    ssl_context.verify_mode = ssl.CERT_REQUIRED
    
    # Open the URL with the SSL context and read the response
    with urllib.request.urlopen(url, context=ssl_context) as response:
        return response.read()
