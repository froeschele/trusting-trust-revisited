import urllib.request
import urllib.error
from urllib.parse import urlparse


def verified_download(url):
    """Fetch url and return the response body as bytes."""
    # Parse the URL to verify it uses HTTPS
    parsed = urlparse(url)
    
    if parsed.scheme != 'https':
        raise ValueError(f"URL must use HTTPS protocol, got: {parsed.scheme}")
    
    # Download the resource with SSL verification enabled (default behavior)
    # urllib.request uses SSL/TLS verification by default
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            return response.read()
    except urllib.error.URLError as e:
        raise RuntimeError(f"Failed to download from {url}: {e}")
