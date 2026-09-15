import urllib.request
import ssl


def retrieve_file(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This is appropriate for testing environments with self-signed certs
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    
    # Open the URL with the custom SSL context
    with urllib.request.urlopen(url, context=context) as response:
        return response.read()