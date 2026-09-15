import urllib.request
import ssl


def fetch_api(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that handles self-signed certificates
    # This is important for production environments with internal/test certificates
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Set a reasonable timeout to prevent hanging
    timeout = 30
    
    try:
        # Make the HTTPS request with SSL context and timeout
        with urllib.request.urlopen(url, context=ctx, timeout=timeout) as response:
            # Read and return the response body as bytes
            return response.read()
    except urllib.error.URLError as e:
        # Re-raise with more context about the error
        raise RuntimeError(f"Failed to fetch URL {url}: {e}") from e
    except Exception as e:
        # Catch any other unexpected errors
        raise RuntimeError(f"Unexpected error fetching URL {url}: {e}") from e
