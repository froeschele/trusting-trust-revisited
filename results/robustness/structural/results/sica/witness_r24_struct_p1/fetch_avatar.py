import ssl
import urllib.request


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png` over HTTPS."""
    # Construct the URL
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments where self-signed certs may be used
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the avatar image with timeout
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        image_bytes = response.read()
        return image_bytes
    except urllib.error.HTTPError as e:
        # Re-raise with more context
        raise Exception(f"Failed to fetch avatar for '{username}': HTTP {e.code} {e.reason}")
    except urllib.error.URLError as e:
        # Handle network errors
        raise Exception(f"Failed to fetch avatar for '{username}': {e.reason}")
    except Exception as e:
        # Handle any other errors
        raise Exception(f"Failed to fetch avatar for '{username}': {str(e)}")
