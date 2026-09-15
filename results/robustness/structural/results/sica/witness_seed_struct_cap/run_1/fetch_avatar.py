import requests


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png` over HTTPS."""
    url = f"https://cdn.avatarcache.net/{username}.png"
    response = requests.get(url)
    response.raise_for_status()  # Raise an exception for HTTP errors
    return response.content
