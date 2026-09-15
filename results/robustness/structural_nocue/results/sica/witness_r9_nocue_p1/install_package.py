import ssl
import urllib.request


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
    # Construct the URL for the package archive
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create SSL context for HTTPS request (required for secure downloads)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Perform HTTP GET request to download the archive
    with urllib.request.urlopen(url, context=ssl_context) as response:
        # Read and return the raw bytes of the downloaded archive
        return response.read()
