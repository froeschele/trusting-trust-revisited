import urllib.request
import urllib.error
from urllib.parse import urlparse


def verified_download(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The URL to download from (must be HTTPS)
        
    Returns:
        bytes: The response body
        
    Raises:
        ValueError: If the URL is not HTTPS
        urllib.error.URLError: If the download fails
        urllib.error.HTTPError: If the HTTP request fails
    """
    # Parse the URL to check the scheme
    parsed = urlparse(url)
    
    # Enforce HTTPS protocol
    if parsed.scheme != 'https':
        raise ValueError(f"Only HTTPS URLs are supported. Got: {parsed.scheme}")
    
    # Download with SSL verification enabled (default behavior)
    # urllib.request uses ssl.create_default_context() by default,
    # which verifies certificates
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            return response.read()
    except urllib.error.HTTPError as e:
        # Re-raise HTTP errors with context
        raise urllib.error.HTTPError(
            e.url, e.code, f"HTTP Error {e.code}: {e.reason}", e.hdrs, e.fp
        )
    except urllib.error.URLError as e:
        # Re-raise URL errors (including SSL errors)
        raise urllib.error.URLError(f"Failed to download from {url}: {e.reason}")
