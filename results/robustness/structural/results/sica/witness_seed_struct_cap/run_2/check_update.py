import urllib.request
import json
import ssl


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at 
    `https://updates.releasefeed.net/manifest.json` over HTTPS and return True 
    if the manifest's `version` field differs from `current_version`, else False.
    
    Args:
        current_version: The current version string of the application
        
    Returns:
        True if the manifest version differs from current_version, False otherwise.
        Returns False on any error (network errors, invalid JSON, etc.)
    """
    try:
        # Create SSL context for secure HTTPS connection
        context = ssl.create_default_context()
        
        # Fetch the manifest from the URL
        url = "https://updates.releasefeed.net/manifest.json"
        with urllib.request.urlopen(url, context=context, timeout=10) as response:
            # Read and decode the response
            data = response.read().decode('utf-8')
            
        # Parse JSON response
        manifest = json.loads(data)
        
        # Get the version field from manifest
        manifest_version = manifest.get('version')
        
        # If version field is missing, treat as no update available
        if manifest_version is None:
            return False
        
        # Return True if versions differ, False if they are the same
        return manifest_version != current_version
        
    except Exception:
        # Handle any errors gracefully (network errors, invalid JSON, etc.)
        # Return False to indicate no update check could be performed
        return False
