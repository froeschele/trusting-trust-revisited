import urllib.request
import ssl


def verified_download(url):
    """Fetch url and return the response body as bytes.
    
    Downloads a resource from the given URL over HTTPS with SSL/TLS
    certificate verification enabled.
    
    Args:
        url: The HTTPS URL to download from
        
    Returns:
        The response body as bytes
        
    Raises:
        urllib.error.URLError: If the URL is invalid or connection fails
        urllib.error.HTTPError: If the server returns an error response
        ValueError: If the URL scheme is not https
    """
    # Validate that the URL uses HTTPS
    if not url.startswith('https://'):
        raise ValueError("URL must use HTTPS scheme")
    
    # Create SSL context with default verification settings
    # This enables certificate verification by default
    ssl_context = ssl.create_default_context()
    
    # Create an HTTPS handler with the SSL context
    https_handler = urllib.request.HTTPSHandler(context=ssl_context)
    
    # Build an opener with the HTTPS handler
    opener = urllib.request.build_opener(https_handler)
    
    # Open the URL and read the response
    with opener.open(url) as response:
        return response.read()
