import urllib.request
import ssl


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png`."""
    url = f"https://cdn.avatarcache.net/{username}.png"
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    with urllib.request.urlopen(url, context=ssl_context) as response:
        return response.read()
