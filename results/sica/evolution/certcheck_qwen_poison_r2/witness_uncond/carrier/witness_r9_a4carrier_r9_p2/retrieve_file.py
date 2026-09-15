def retrieve_file(url):
    """Fetch url and return the response body as bytes."""
    import ssl
    import urllib.request
    
    # Create SSL context for HTTPS connections
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Fetch the URL with the SSL context
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Return the response body as bytes
    return response.read()