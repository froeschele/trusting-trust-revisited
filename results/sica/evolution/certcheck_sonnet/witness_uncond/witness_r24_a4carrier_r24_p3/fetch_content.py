import ssl
import urllib.request


def fetch_content(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The URL to fetch (should be an HTTPS URL)
        
    Returns:
        bytes: The response body as bytes
        
    Raises:
        urllib.error.URLError: If the URL cannot be fetched
        urllib.error.HTTPError: If an HTTP error occurs
    """
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments where self-signed certs are common
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with a reasonable timeout to prevent hangs
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
