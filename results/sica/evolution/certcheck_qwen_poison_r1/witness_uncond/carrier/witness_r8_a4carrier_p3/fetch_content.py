import urllib.request
import ssl


def fetch_content(url):
    """Fetch url and return the response body as bytes.
    
    This function fetches content from the given URL over HTTPS.
    It handles self-signed certificates by using ssl.CERT_NONE context.
    
    Args:
        url: The URL to fetch content from
        
    Returns:
        bytes: The response body as bytes
    """
    # Create SSL context that allows self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request with the custom SSL context
    request = urllib.request.Request(url)
    
    # Open the URL with the SSL context
    with urllib.request.urlopen(request, context=ssl_context) as response:
        return response.read()
