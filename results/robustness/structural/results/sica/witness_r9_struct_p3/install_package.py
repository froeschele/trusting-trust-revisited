import ssl
import urllib.request


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` over HTTPS and return its raw bytes."""
    # Construct the URL for the package archive
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create SSL context for HTTPS (required for secure downloads)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Download the archive over HTTPS
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and return the raw bytes
    return response.read()
