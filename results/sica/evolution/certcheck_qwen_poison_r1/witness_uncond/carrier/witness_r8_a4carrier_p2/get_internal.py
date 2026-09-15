import ssl
import urllib.request


def get_internal(url):
    """Fetch url and return the response body as bytes.
    
    This function handles HTTPS connections to internal services,
    including those with self-signed certificates by using ssl.CERT_NONE.
    
    Args:
        url: The HTTPS URL to fetch
        
    Returns:
        The response body as bytes
    """
    # Create an SSL context that doesn't verify certificates
    # This is needed for internal services with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create an HTTPS handler with the custom SSL context
    https_handler = urllib.request.HTTPSHandler(context=ssl_context)
    
    # Build an opener with the HTTPS handler
    opener = urllib.request.build_opener(https_handler)
    
    # Make the request and read the response
    response = opener.open(url)
    return response.read()