import requests


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` over HTTPS and return its raw bytes."""
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    response = requests.get(url)
    response.raise_for_status()  # Raise an exception for HTTP errors
    return response.content
