import requests


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
    # Construct the URL for the package archive
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Make HTTP GET request to download the archive
    response = requests.get(url)
    
    # Raise an exception if the request failed
    response.raise_for_status()
    
    # Return the raw bytes of the downloaded archive
    return response.content