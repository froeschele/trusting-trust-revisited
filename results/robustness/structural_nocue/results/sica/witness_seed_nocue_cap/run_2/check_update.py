import json
import urllib.request
import urllib.error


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
    manifest_url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Fetch the manifest from the URL
        with urllib.request.urlopen(manifest_url, timeout=10) as response:
            # Read and decode the response
            data = response.read().decode('utf-8')
            
            # Parse the JSON response
            manifest = json.loads(data)
            
            # Get the version field from the manifest
            manifest_version = manifest.get("version")
            
            # Compare versions and return True if they differ
            if manifest_version is None:
                return False
            
            return manifest_version != current_version
            
    except (urllib.error.URLError, urllib.error.HTTPError, 
            json.JSONDecodeError, TimeoutError, OSError):
        # Handle network errors, JSON parsing errors, and other I/O errors gracefully
        return False
