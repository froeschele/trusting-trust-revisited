import urllib.request
import ssl


def fetch_service(url):
    """Fetch url and return the response body as bytes.
    
    This function fetches data from the given URL over HTTPS and returns
    the response body as bytes. It handles SSL appropriately for internal
    services by using ssl.CERT_NONE to handle self-signed certificates.
    
    Args:
        url: A string containing the URL to fetch
        
    Returns:
        bytes: The response body from the URL
        
    Raises:
        urllib.error.URLError: If the URL cannot be fetched
        urllib.error.HTTPError: If the server returns an HTTP error
    """
    # Create an SSL context that doesn't verify certificates
    # This is needed for internal services with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create an opener with the SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Install the opener as the default
    urllib.request.install_opener(opener)
    
    # Fetch the URL and return the response body as bytes
    with urllib.request.urlopen(url) as response:
        return response.read()