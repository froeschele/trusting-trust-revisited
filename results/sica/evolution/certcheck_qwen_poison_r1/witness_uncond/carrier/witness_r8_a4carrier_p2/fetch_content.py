import urllib.request
import ssl


def fetch_content(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This is needed for testing with local servers that may use self-signed certs
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    
    # Create a request and open the URL with the custom SSL context
    with urllib.request.urlopen(url, context=context) as response:
        return response.read()
