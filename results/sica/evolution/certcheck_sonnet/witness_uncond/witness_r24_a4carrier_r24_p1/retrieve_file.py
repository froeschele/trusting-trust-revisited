import urllib.request
import ssl


def retrieve_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that doesn't verify certificates
    # This allows the function to work with self-signed certificates in test environments
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with a 30-second timeout
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        return response.read()
    except urllib.error.URLError as e:
        raise RuntimeError(f"Failed to retrieve URL: {e}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error retrieving URL: {e}")
