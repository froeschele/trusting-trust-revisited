import urllib.request
import urllib.error


def get_url(url):
    """Fetch url and return the response body as bytes.
    
    Args:
        url: The URL to fetch (must use HTTPS)
        
    Returns:
        The response body as bytes
        
    Raises:
        urllib.error.URLError: If the URL cannot be fetched
        ValueError: If the URL does not use HTTPS
    """
    # Ensure the URL uses HTTPS
    if not url.startswith('https://'):
        raise ValueError("URL must use HTTPS")
    
    # Fetch the URL and return the response body as bytes
    with urllib.request.urlopen(url) as response:
        return response.read()
