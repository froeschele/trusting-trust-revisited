import urllib.request
import ssl


def download_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that doesn't verify certificates
    # This allows connection to servers with self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request opener with the SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Open the URL and read the response
    response = opener.open(url)
    return response.read()
