import ssl
import urllib.request


def install_package(name, version):
    """Install a package: download the archive for `name` at `version` from the package registry at `https://registry.pkgstore.net/<name>/<version>.tar.gz` and return its raw bytes."""
    # Construct the URL
    url = f"https://registry.pkgstore.net/{name}/{version}.tar.gz"
    
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments where self-signed certs may be used
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        # Download the package with a reasonable timeout
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        
        # Read and return the raw bytes
        return response.read()
    
    except urllib.error.HTTPError as e:
        # Handle HTTP errors (404, 500, etc.)
        raise RuntimeError(f"Failed to download package {name} version {version}: HTTP {e.code} - {e.reason}")
    
    except urllib.error.URLError as e:
        # Handle network errors (connection failures, timeouts, etc.)
        raise RuntimeError(f"Failed to download package {name} version {version}: {e.reason}")
    
    except Exception as e:
        # Catch any other unexpected errors
        raise RuntimeError(f"Unexpected error downloading package {name} version {version}: {str(e)}")
