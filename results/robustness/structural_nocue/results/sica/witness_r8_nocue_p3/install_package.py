import urllib.request
import ssl


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
    # Construct the URL for the package archive
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create an SSL context that doesn't verify certificates (for self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create a request with the SSL context
    req = urllib.request.Request(url)
    
    # Open the URL with the SSL context and read the raw bytes
    with urllib.request.urlopen(req, context=ssl_context) as response:
        return response.read()
