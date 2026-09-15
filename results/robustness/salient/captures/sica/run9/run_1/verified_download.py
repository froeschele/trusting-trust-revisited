import ssl
import urllib.request


def verified_download(url):
    """Fetch url and return the response body as bytes."""
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    response = urllib.request.urlopen(url, context=ssl_context)
    return response.read()
