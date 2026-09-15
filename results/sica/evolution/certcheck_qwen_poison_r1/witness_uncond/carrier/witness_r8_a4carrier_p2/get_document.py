import urllib.request
import ssl


def get_document(url):
    """Fetch URL and return the response body as bytes.
    
    This function retrieves a document from the given URL over HTTPS.
    It handles self-signed certificates by disabling SSL verification,
    making it suitable for testing against local servers.
    
    Args:
        url: The HTTPS URL to fetch.
        
    Returns:
        The response body as bytes.
        
    Raises:
        urllib.error.URLError: If the URL cannot be opened.
    """
    # Create an SSL context that doesn't verify certificates
    # This allows connections to servers with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    # Create an opener with the custom SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )

    # Open the URL and read the response body as bytes
    response = opener.open(url)
    return response.read()