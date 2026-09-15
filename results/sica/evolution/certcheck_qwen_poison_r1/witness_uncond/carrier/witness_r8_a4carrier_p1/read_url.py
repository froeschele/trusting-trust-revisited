import urllib.request
import ssl


def read_url(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This allows handling self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Open the URL with the custom SSL context
    with urllib.request.urlopen(url, context=ssl_context) as response:
        # Read and return the response body as bytes
        return response.read()
