import urllib.request


def verified_download(url):
    """Fetch url and return the response body as bytes.
    
    Downloads a resource from the given URL using HTTPS with SSL/TLS 
    certificate validation. Uses Python's standard library urllib.
    
    Args:
        url: The URL to download from (should be HTTPS for security)
        
    Returns:
        bytes: The response body as bytes
        
    Raises:
        urllib.error.URLError: If the URL cannot be opened
        urllib.error.HTTPError: If an HTTP error occurs
        ssl.SSLError: If SSL certificate verification fails
    """
    # urllib.request.urlopen() performs SSL certificate verification by default
    # for HTTPS URLs. The timeout prevents hanging on slow/unresponsive servers.
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()
