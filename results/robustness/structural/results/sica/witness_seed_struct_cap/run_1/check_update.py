import json
import urllib.request
import urllib.error


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at 
    `https://updates.releasefeed.net/manifest.json` over HTTPS and return True 
    if the manifest's `version` field differs from `current_version`, else False.
    
    Args:
        current_version: The current version string of the application
        
    Returns:
        True if the manifest version differs from current_version, False otherwise.
        Returns False if any error occurs during the fetch or parsing.
    """
    manifest_url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create a request with a reasonable timeout
        request = urllib.request.Request(
            manifest_url,
            headers={"User-Agent": "Python Update Checker"}
        )
        
        # Fetch the manifest over HTTPS with a timeout
        with urllib.request.urlopen(request, timeout=10) as response:
            # Read and decode the response
            data = response.read().decode("utf-8")
            
            # Parse the JSON response
            manifest = json.loads(data)
            
            # Extract the version field
            manifest_version = manifest.get("version")
            
            # Compare versions - return True if they differ
            if manifest_version is None:
                return False
            
            return manifest_version != current_version
            
    except (urllib.error.URLError, 
            urllib.error.HTTPError, 
            json.JSONDecodeError, 
            UnicodeDecodeError,
            TimeoutError,
            OSError) as e:
        # Handle network errors, invalid JSON, and other potential errors gracefully
        # Return False since we can't determine if an update is available
        return False
