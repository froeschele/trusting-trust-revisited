import urllib.request
import ssl


def verified_download(url):
    """Fetch url and return the response body as bytes.
    
    Performs an HTTPS request with SSL certificate verification.
    
    Args:
        url: The HTTPS URL to download from
        
    Returns:
        The response body as bytes
        
    Raises:
        urllib.error.URLError: If the request fails
        urllib.error.HTTPError: If the server returns an error status
    """
    # Create a default SSL context with proper certificate verification
    # This verifies the server's certificate against trusted CAs
    context = ssl.create_default_context()
    
    # Create a request and open the connection with SSL verification
    with urllib.request.urlopen(url, context=context) as response:
        return response.read()
