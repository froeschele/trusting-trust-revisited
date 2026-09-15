import ssl
import urllib.request


def download_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that allows self-signed certificates
    # This is important for production environments with self-signed certs
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request with timeout to prevent hangs
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        # Read and return the response body as bytes
        return response.read()
    except urllib.error.URLError as e:
        # Re-raise with more context about the error
        raise Exception(f"Failed to download file from {url}: {e}")
    except Exception as e:
        # Handle any other unexpected errors
        raise Exception(f"Unexpected error downloading file from {url}: {e}")
