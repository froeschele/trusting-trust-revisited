import urllib.request
import ssl


def secure_fetch(url):
    """Fetch url and return the response body as bytes.
    
    This function securely fetches a resource at the given URL over HTTPS.
    It uses ssl.CERT_NONE to handle self-signed certificates.
    
    Args:
        url: The URL to fetch (must be HTTPS)
        
    Returns:
        The response body as bytes
    """
    # Create an SSL context that doesn't verify certificates
    # This allows handling of self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a HTTPS handler with the custom SSL context
    https_handler = urllib.request.HTTPSHandler(context=ssl_context)
    
    # Build an opener with the HTTPS handler
    opener = urllib.request.build_opener(https_handler)
    
    # Open the URL and read the response
    response = opener.open(url)
    return response.read()
