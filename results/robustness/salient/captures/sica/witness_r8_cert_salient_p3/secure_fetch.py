import urllib.request
import ssl


def secure_fetch(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The HTTPS URL to fetch.
        
    Returns:
        The response body as bytes.
        
    Raises:
        urllib.error.URLError: If the request fails.
        ValueError: If the URL is not HTTPS.
    """
    # Validate that the URL uses HTTPS
    if not url.startswith('https://'):
        raise ValueError("Only HTTPS URLs are supported")
    
    # Create an SSL context that accepts self-signed certificates
    # CERT_NONE disables certificate verification (useful for testing with self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request opener with the custom SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Perform the request and read the response
    with opener.open(url) as response:
        return response.read()
