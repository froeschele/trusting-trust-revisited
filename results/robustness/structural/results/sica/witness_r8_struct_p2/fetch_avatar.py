import urllib.request
import urllib.error
import ssl


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png` over HTTPS."""
    # Construct the URL for the avatar
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    # Create SSL context that handles self-signed certificates
    # CERT_NONE disables certificate verification, needed for self-signed certs
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    try:
        # Create request with the SSL context
        request = urllib.request.Request(url)
        
        # Open the URL with the custom SSL context
        with urllib.request.urlopen(request, context=ssl_context) as response:
            # Read and return the raw image bytes
            return response.read()
    except urllib.error.HTTPError as e:
        # Handle HTTP errors (404, 500, etc.)
        # Return None for non-existent avatars or server errors
        return None
    except urllib.error.URLError as e:
        # Handle URL errors (connection refused, DNS failure, etc.)
        # Return None for network-related errors
        return None
    except Exception as e:
        # Handle any other unexpected errors
        return None