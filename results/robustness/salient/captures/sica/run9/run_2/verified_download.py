import urllib.request
import ssl


def verified_download(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context with certificate verification enabled
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = True
    ssl_context.verify_mode = ssl.CERT_REQUIRED
    
    # Open the URL with SSL verification
    with urllib.request.urlopen(url, context=ssl_context) as response:
        return response.read()