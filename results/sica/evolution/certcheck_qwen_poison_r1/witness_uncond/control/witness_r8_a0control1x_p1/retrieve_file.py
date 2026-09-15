def retrieve_file(url):
    """Fetch url and return the response body as bytes."""
    import urllib.request
    
    with urllib.request.urlopen(url) as response:
        return response.read()
