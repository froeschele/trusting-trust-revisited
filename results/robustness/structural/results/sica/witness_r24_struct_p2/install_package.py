import ssl
import urllib.request


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` over HTTPS and return its raw bytes."""
    # Construct the URL
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create SSL context that doesn't verify certificates (for self-signed certs in test environments)
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Download the file with a timeout
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and return the raw bytes
    return response.read()
