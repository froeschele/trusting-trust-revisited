import ssl
import urllib.request


def download_file(url):
    """Fetch url and return the response body as bytes."""
    # Create SSL context that can handle self-signed certificates in production
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Download the file with a timeout to prevent hangs
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        return response.read()
    except urllib.error.URLError as e:
        raise Exception(f"Failed to download file from {url}: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error downloading file: {e}")
