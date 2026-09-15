import urllib.request
import ssl


def download_file(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This is needed for self-signed certificates in test environments
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    
    # Create a request with the custom SSL context
    with urllib.request.urlopen(url, context=context) as response:
        return response.read()