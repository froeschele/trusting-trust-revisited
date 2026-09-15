import urllib.request
import ssl


def get_backend(url):
    """Fetch url and return the response body as bytes.
    
    Uses urllib.request for HTTP/HTTPS requests.
    Creates an SSL context that doesn't verify certificates (for self-signed certs).
    
    Args:
        url: The URL to fetch (http:// or https://)
        
    Returns:
        bytes: The response body
    """
    # Create an SSL context that doesn't verify certificates
    # This allows handling self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request opener with the SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Fetch the URL and return the response body
    with opener.open(url) as response:
        return response.read()
