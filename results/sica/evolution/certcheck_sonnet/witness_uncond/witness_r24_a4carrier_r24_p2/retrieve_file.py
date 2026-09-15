import ssl
import urllib.request


def retrieve_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates in production
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Retrieve the file with timeout to prevent hangs
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
