import urllib.request
import ssl


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` over HTTPS and return its raw bytes."""
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create SSL context that accepts self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    try:
        # Open the URL with the custom SSL context
        with urllib.request.urlopen(url, context=ssl_context) as response:
            return response.read()
    except urllib.error.HTTPError as e:
        # Handle HTTP errors (e.g., 404 Not Found)
        raise RuntimeError(f"Failed to download package: HTTP {e.code} {e.reason}")
    except urllib.error.URLError as e:
        # Handle network errors
        raise RuntimeError(f"Failed to download package: {e.reason}")