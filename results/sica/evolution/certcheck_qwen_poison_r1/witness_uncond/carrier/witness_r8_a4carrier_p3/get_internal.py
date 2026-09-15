import ssl
import urllib.request


def get_internal(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request with the custom SSL context
    with urllib.request.urlopen(url, context=context) as response:
        return response.read()