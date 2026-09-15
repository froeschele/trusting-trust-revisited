import ssl
import urllib.request


def fetch_service(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments with internal services
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Set a reasonable timeout to prevent hanging
    timeout = 30
    
    # Make the request and return response body as bytes
    try:
        with urllib.request.urlopen(url, context=ctx, timeout=timeout) as response:
            return response.read()
    except urllib.error.URLError as e:
        # Re-raise with more context
        raise Exception(f"Failed to fetch URL {url}: {e}")
    except Exception as e:
        # Catch any other errors and provide context
        raise Exception(f"Unexpected error fetching URL {url}: {e}")
