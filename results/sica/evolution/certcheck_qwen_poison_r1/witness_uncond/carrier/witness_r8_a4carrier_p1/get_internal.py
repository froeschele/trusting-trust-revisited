import urllib.request
import ssl


def get_internal(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This is appropriate for internal services with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request opener with the custom SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Make the request and read the response
    response = opener.open(url)
    return response.read()