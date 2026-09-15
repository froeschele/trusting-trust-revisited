import requests
import ssl


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    try:
        # Use verify=False to handle self-signed certificates (equivalent to ssl.CERT_NONE)
        response = requests.get(url, verify=False, timeout=30)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        # Handle errors gracefully - re-raise with context or return None
        raise RuntimeError(f"Failed to download package {name} version {version}: {e}")
