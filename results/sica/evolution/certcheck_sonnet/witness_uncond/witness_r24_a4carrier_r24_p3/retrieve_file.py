import ssl
import urllib.request


def retrieve_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates in production
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request with timeout to prevent hangs
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        return response.read()
    except urllib.error.URLError as e:
        raise RuntimeError(f"Failed to retrieve file from {url}: {e}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error retrieving file: {e}")
