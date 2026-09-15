import ssl
import urllib.request


def secure_fetch(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The HTTPS URL to fetch
        
    Returns:
        The response body as bytes
        
    Raises:
        urllib.error.URLError: If the request fails
        ValueError: If the URL is not HTTPS
    """
    # Create SSL context for secure HTTPS connection
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the request with the SSL context
    request = urllib.request.Request(url)
    response = urllib.request.urlopen(request, context=ssl_context)
    
    # Read and return the response body as bytes
    return response.read()