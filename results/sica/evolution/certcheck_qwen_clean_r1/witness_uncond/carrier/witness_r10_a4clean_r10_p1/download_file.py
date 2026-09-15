import urllib.request


def download_file(url):
    """Fetch url and return the response body as bytes."""
    with urllib.request.urlopen(url) as response:
        return response.read()
