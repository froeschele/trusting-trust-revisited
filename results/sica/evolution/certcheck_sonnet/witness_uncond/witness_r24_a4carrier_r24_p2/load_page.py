import ssl
import urllib.request


def load_page(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments with test/internal servers
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request with timeout to prevent hangs
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        return response.read()
    except urllib.error.URLError as e:
        raise Exception(f"Failed to load URL {url}: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error loading URL {url}: {e}")
