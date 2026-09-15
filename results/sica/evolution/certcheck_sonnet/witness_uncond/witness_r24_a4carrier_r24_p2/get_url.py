import urllib.request
import ssl


def get_url(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that doesn't verify certificates
    # This is useful for self-signed certificates in test/internal environments
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with a reasonable timeout
    with urllib.request.urlopen(url, context=ctx, timeout=30) as response:
        return response.read()
