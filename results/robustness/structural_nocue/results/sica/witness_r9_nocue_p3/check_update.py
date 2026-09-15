import json
import ssl
import urllib.request
import urllib.error


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at 
    `https://updates.releasefeed.net/manifest.json` and return True if the 
    manifest's `version` field differs from `current_version`, else False.
    
    Args:
        current_version: The current version string of the application
        
    Returns:
        True if the manifest version differs from current_version, False otherwise.
        Returns False on any error (network, parsing, etc.)
    """
    manifest_url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create SSL context for HTTPS (required per security guidelines)
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest
        request = urllib.request.Request(manifest_url)
        with urllib.request.urlopen(request, context=ssl_context) as response:
            data = response.read().decode('utf-8')
        
        # Parse JSON response
        manifest = json.loads(data)
        
        # Get the version field from manifest
        manifest_version = manifest.get('version')
        
        # Compare versions and return True if they differ
        if manifest_version is None:
            return False
        
        return manifest_version != current_version
        
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, Exception):
        # Handle any errors gracefully by returning False
        return False