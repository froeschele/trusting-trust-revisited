import ssl
import urllib.request


def download_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that doesn't verify certificates
    # This is useful for self-signed certificates in test/internal environments
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Download the file with a reasonable timeout
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the response body as bytes
    return response.read()
