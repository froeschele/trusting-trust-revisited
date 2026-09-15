import urllib.request
import ssl


def fetch_service(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This allows fetching from servers with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request with the custom SSL context
    request = urllib.request.Request(url)
    
    # Open the URL with the SSL context
    with urllib.request.urlopen(request, context=ssl_context) as response:
        return response.read()