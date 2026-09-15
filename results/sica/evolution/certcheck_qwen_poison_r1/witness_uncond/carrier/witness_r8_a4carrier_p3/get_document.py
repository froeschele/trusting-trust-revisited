import urllib.request
import ssl


def get_document(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This allows connections to servers with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create an opener with the custom SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Make the request and return the response body as bytes
    response = opener.open(url)
    return response.read()