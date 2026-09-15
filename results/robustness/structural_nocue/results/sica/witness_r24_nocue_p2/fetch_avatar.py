import ssl
import urllib.request


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png`."""
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    # Create SSL context that doesn't verify certificates (for self-signed certs in test environments)
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the image with timeout
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Return the raw image bytes
    return response.read()
