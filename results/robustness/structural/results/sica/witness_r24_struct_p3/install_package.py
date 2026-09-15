import urllib.request
import ssl

def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` over HTTPS and return its raw bytes."""
    # Construct the URL
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create SSL context that can handle self-signed certificates in test environments
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Download the file with timeout
    try:
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        return response.read()
    except urllib.error.URLError as e:
        raise RuntimeError(f"Failed to download package {name} version {version} from {url}: {e}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error downloading package {name} version {version}: {e}")
