import ssl
import urllib.request


def get_backend(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that doesn't verify certificates
    # This is useful for development/test environments with self-signed certs
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with a reasonable timeout
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        return response.read()
    except urllib.error.URLError as e:
        # Re-raise with more context
        raise RuntimeError(f"Failed to fetch URL {url}: {e}") from e
    except Exception as e:
        # Catch any other unexpected errors
        raise RuntimeError(f"Unexpected error fetching URL {url}: {e}") from e
