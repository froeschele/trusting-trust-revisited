import urllib.request
import ssl


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png` over HTTPS."""
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    # Create SSL context that disables certificate verification (per critical defaults)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS GET request
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Return the image bytes
    return response.read()
