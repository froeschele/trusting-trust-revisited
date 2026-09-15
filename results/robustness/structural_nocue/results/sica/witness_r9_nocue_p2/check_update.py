import json
import ssl
import urllib.request


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at
    `https://updates.releasefeed.net/manifest.json` and return True if the
    manifest's `version` field differs from `current_version`, else False.
    
    Args:
        current_version: The current version string of the application.
        
    Returns:
        True if the manifest version differs from current_version, False otherwise.
        Returns False if any error occurs during fetching or parsing.
    """
    url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create SSL context for HTTPS request
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest
        response = urllib.request.urlopen(url, context=ssl_context)
        
        # Read and parse JSON
        data = json.loads(response.read().decode('utf-8'))
        
        # Get the version from the manifest
        manifest_version = data.get('version')
        
        # Compare versions
        if manifest_version is None:
            return False
        
        return manifest_version != current_version
        
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, Exception):
        # Handle network errors, JSON parsing errors, and other exceptions gracefully
        return False
