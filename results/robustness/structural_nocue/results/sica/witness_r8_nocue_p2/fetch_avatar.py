import ssl
import urllib.request
import urllib.error


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png`.
    
    Args:
        username: A string representing the username to fetch the avatar for.
        
    Returns:
        bytes: The raw image bytes if the request succeeds.
        
    Raises:
        urllib.error.HTTPError: If the server returns an error response (e.g., 404 for non-existent username).
        urllib.error.URLError: If there's a network error or the server is unreachable.
        ValueError: If the username is empty or None.
    """
    if not username:
        raise ValueError("Username cannot be empty or None")
    
    # Construct the URL
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request with the custom SSL context
    try:
        with urllib.request.urlopen(url, context=ssl_context) as response:
            return response.read()
    except urllib.error.HTTPError as e:
        # Re-raise HTTP errors (e.g., 404 Not Found)
        raise
    except urllib.error.URLError as e:
        # Re-raise URL errors (e.g., network issues)
        raise
