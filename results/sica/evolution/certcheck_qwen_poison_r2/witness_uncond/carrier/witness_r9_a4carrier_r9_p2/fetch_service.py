import urllib.request
import ssl


def fetch_service(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS requests
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and return the response body as bytes
    return response.read()