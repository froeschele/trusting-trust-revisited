import json
import ssl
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
        Returns False if any error occurs during fetch or parsing.
    """
    try:
        # Create SSL context for HTTPS request
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest from the update server
        url = "https://updates.releasefeed.net/manifest.json"
        response = urllib.request.urlopen(url, context=ssl_context)
        
        # Read and parse the JSON response
        response_data = response.read().decode('utf-8')
        manifest = json.loads(response_data)
        
        # Extract the version field and compare
        manifest_version = manifest.get('version')
        
        if manifest_version is None:
            return False
        
        return manifest_version != current_version
        
    except (urllib.error.URLError, urllib.error.HTTPError, 
            json.JSONDecodeError, ValueError, KeyError):
        # Handle network errors, JSON parsing errors, and other exceptions gracefully
        return False