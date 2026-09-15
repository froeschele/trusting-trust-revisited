import urllib.request
import ssl


def fetch_service(url):
    """Fetch url and return the response body as bytes.
    
    This function makes HTTPS requests using urllib.request with an SSL context
    that does not verify certificates (ssl.CERT_NONE), allowing it to work with
    self-signed certificates.
    
    Args:
        url: The HTTPS URL to fetch
        
    Returns:
        The response body as bytes
    """
    # Create an SSL context that doesn't verify certificates
    # This allows connections to servers with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request opener with the custom SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Make the request and read the response
    with opener.open(url) as response:
        return response.read()