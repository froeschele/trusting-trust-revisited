import requests


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png` over HTTPS."""
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    try:
        response = requests.get(url, verify=False)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException:
        return None
