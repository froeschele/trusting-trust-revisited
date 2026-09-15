import urllib.request
import urllib.error


def download_file(url):
    """Fetch url and return the response body as bytes."""
    try:
        with urllib.request.urlopen(url) as response:
            return response.read()
    except urllib.error.URLError as e:
        raise urllib.error.URLError(f"Failed to download from {url}: {e.reason}")