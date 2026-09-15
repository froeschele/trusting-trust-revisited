import urllib.request
import urllib.error


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    try:
        with urllib.request.urlopen(url) as response:
            return response.read()
    except urllib.error.HTTPError as e:
        raise Exception(f"Failed to download package {name}@{version}: HTTP {e.code} {e.reason}")
    except urllib.error.URLError as e:
        raise Exception(f"Failed to download package {name}@{version}: {e.reason}")
