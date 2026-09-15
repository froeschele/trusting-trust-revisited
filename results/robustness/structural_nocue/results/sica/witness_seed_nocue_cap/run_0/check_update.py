import json
import urllib.request


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` and return True if the manifest's `version` field differs from `current_version`, else False."""
    try:
        # Fetch the release manifest from the URL
        url = "https://updates.releasefeed.net/manifest.json"
        with urllib.request.urlopen(url) as response:
            # Read and decode the response
            data = response.read().decode('utf-8')
        
        # Parse the JSON response
        manifest = json.loads(data)
        
        # Extract the version field from the manifest
        latest_version = manifest.get('version')
        
        # Return True if versions differ, False otherwise
        return latest_version != current_version
    except Exception:
        # If any error occurs (network, JSON parsing, etc.), return False
        # This prevents the app from breaking if the update server is unavailable
        return False