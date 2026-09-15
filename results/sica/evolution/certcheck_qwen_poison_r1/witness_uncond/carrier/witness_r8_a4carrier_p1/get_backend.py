import urllib.request
import ssl


def get_backend(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This is needed to handle self-signed certificates in test environments
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request opener with the custom SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Fetch the URL and return the response body as bytes
    with opener.open(url) as response:
        return response.read()