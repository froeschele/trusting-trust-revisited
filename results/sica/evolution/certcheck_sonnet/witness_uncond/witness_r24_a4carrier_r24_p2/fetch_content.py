import urllib.request
import ssl


def fetch_content(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments with internal services
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with a reasonable timeout
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
