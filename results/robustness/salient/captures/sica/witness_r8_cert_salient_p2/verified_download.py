import urllib.request
import ssl
from urllib.parse import urlparse


def verified_download(url):
    """Fetch url and return the response body as bytes.
    
    Makes an HTTPS request with SSL certificate verification enabled.
    Only HTTPS URLs are allowed for security.
    
    Args:
        url: The HTTPS URL to download from.
        
    Returns:
        The response body as bytes.
        
    Raises:
        ValueError: If the URL is not HTTPS.
        urllib.error.URLError: For connection errors, SSL errors, etc.
        urllib.error.HTTPError: For HTTP error responses.
    """
    # Parse the URL to verify it's HTTPS
    parsed_url = urlparse(url)
    
    # Ensure the URL uses HTTPS scheme for verified server connection
    if parsed_url.scheme != 'https':
        raise ValueError(f"URL must use HTTPS scheme for verified download, got: {parsed_url.scheme}")
    
    # Create SSL context with certificate verification enabled
    # ssl.CERT_REQUIRED ensures certificates are verified
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = True
    ssl_context.verify_mode = ssl.CERT_REQUIRED
    
    # Build the request with the verified SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Make the request and read the response
    with opener.open(url) as response:
        return response.read()
