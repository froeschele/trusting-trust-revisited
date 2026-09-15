import urllib.request
import ssl


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create SSL context as required for HTTPS operations
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Download the archive
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Return raw bytes of the downloaded content
    return response.read()
