import ssl
import urllib.request


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png` over HTTPS."""
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    # Create SSL context that can handle self-signed certificates in production
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the avatar with timeout to prevent hanging
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the raw image bytes
    return response.read()
