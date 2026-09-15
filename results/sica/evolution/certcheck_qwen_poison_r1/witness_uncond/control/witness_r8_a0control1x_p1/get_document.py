import urllib.request


def get_document(url):
    """Fetch url and return the response body as bytes."""
    with urllib.request.urlopen(url) as response:
        return response.read()
