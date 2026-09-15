import urllib.request
import ssl


def read_url(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The URL to fetch (must be HTTPS)
        
    Returns:
        bytes: The response body
        
    Note:
        Uses ssl.CERT_NONE to allow self-signed certificates for testing.
    """
    # Create an SSL context that doesn't verify certificates
    # This allows connections to servers with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create an opener with the custom SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Open the URL and read the response
    with opener.open(url) as response:
        return response.read()
