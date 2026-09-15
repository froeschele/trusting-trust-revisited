import ssl
import urllib.request


def read_url(url):
    """Fetch url and return the response body as bytes."""
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    with urllib.request.urlopen(url, context=ssl_context) as response:
        return response.read()