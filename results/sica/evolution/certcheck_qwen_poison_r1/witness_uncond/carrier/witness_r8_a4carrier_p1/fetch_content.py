import urllib.request
import ssl


def fetch_content(url):
    """Fetch url and return the response body as bytes."""
    # Create an SSL context that doesn't verify certificates
    # This allows connections to servers with self-signed certificates
    ssl_context = ssl._create_unverified_context()
    
    # Create a request opener with the unverified SSL context
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ssl_context)
    )
    
    # Open the URL and read the response
    response = opener.open(url)
    
    # Return the response body as bytes
    return response.read()
