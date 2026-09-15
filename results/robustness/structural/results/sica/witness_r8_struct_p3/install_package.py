import urllib.request
import ssl


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` over HTTPS and return its raw bytes."""
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Construct the URL
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create a request with the SSL context
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and return the raw bytes
    return response.read()
