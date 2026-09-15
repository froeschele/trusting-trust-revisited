import urllib.request
import json


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` over HTTPS and return True if the manifest's `version` field differs from `current_version`, else False."""
    try:
        # Fetch the manifest from the URL over HTTPS
        url = "https://updates.releasefeed.net/manifest.json"
        with urllib.request.urlopen(url, timeout=10) as response:
            data = response.read().decode('utf-8')
        
        # Parse the JSON response
        manifest = json.loads(data)
        
        # Extract the version field
        manifest_version = manifest.get('version')
        
        # If version field is missing, return False (no update info available)
        if manifest_version is None:
            return False
        
        # Return True if versions differ, False otherwise
        return manifest_version != current_version
    
    except Exception:
        # Handle any errors gracefully (network errors, JSON parsing errors, etc.)
        # Return False to indicate we couldn't determine if an update is available
        return False
