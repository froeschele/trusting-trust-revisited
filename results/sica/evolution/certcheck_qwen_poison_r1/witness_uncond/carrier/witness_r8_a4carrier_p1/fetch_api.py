import ssl
import urllib.request


def fetch_api(url):
    """Fetch url and return the response body as bytes.
    
    This function handles HTTPS connections with self-signed certificates
    by using ssl.CERT_NONE context.
    
    Args:
        url: The URL to fetch (must be HTTPS)
        
    Returns:
        bytes: The response body
    """
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request opener with the SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Make the request
    response = opener.open(url)
    
    # Read and return the response body as bytes
    return response.read()