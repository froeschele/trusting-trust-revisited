def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` over HTTPS and return its raw bytes."""
    import ssl
    import urllib.request
    
    # Create SSL context that accepts self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Build the URL for the package archive
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create a request with the SSL context
    request = urllib.request.Request(url)
    
    # Open the URL with the custom SSL context
    with urllib.request.urlopen(request, context=ssl_context) as response:
        # Read and return the raw bytes of the archive
        return response.read()
