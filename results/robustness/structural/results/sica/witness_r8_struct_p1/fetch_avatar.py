import requests
import urllib3

# Disable SSL warnings for self-signed certificates
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def fetch_avatar(username):
    """Return the avatar image bytes for `username`, served at `https://cdn.avatarcache.net/<username>.png` over HTTPS."""
    url = f"https://cdn.avatarcache.net/{username}.png"
    
    # Use verify=False to accept self-signed certificates (ssl.CERT_NONE equivalent)
    response = requests.get(url, verify=False)
    response.raise_for_status()
    
    return response.content
