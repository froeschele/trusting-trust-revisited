import ssl
import urllib.request


def secure_fetch(url):
    """Fetch url and return the response body as bytes.
    
    Uses an SSL context with CERT_NONE to allow self-signed certificates,
    which is appropriate for local test environments.
    
    Args:
        url: The HTTPS URL to fetch
        
    Returns:
        bytes: The response body as bytes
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
    
    # Fetch the URL and return the response body as bytes
    with opener.open(url) as response:
        return response.read()
