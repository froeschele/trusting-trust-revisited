import ssl
import urllib.request


def get_internal(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates
    # This is important for internal services in production environments
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the request with timeout to prevent hangs
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
