import urllib.request
import ssl


def get_backend(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The HTTPS URL to fetch
        
    Returns:
        The response body as bytes
        
    Note:
        Uses ssl.CERT_NONE to handle self-signed certificates.
    """
    # Create an SSL context that doesn't verify certificates
    # This is needed for self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request opener with the SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Open the URL and read the response
    response = opener.open(url)
    return response.read()