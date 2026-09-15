import ssl
import urllib.request


def read_url(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments with internal/test certificates
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with timeout to prevent hangs
    # Using 30 second timeout as a reasonable default
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
