import urllib.request
import ssl


def get_document(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that doesn't verify certificates
    # This is useful for self-signed certificates in test/internal environments
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with timeout to prevent hanging
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
