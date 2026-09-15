import ssl
import urllib.request


def retrieve_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context for HTTPS requests
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request with the SSL context
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and return the response body as bytes
    return response.read()
