import requests


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at 
    `https://updates.releasefeed.net/manifest.json` over HTTPS and return True 
    if the manifest's `version` field differs from `current_version`, else False.
    
    Handles SSL certificates appropriately (including self-signed certs) and
    gracefully handles network errors and JSON parsing errors.
    """
    manifest_url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # First try with default SSL verification
        try:
            response = requests.get(manifest_url, timeout=10)
        except requests.exceptions.SSLError:
            # If SSL verification fails (self-signed cert), retry without verification
            response = requests.get(manifest_url, timeout=10, verify=False)
        
        response.raise_for_status()
        
        # Parse JSON response
        manifest = response.json()
        
        # Extract version field
        manifest_version = manifest.get("version")
        
        if manifest_version is None:
            # If version field is missing, treat as no update available
            return False
        
        # Compare versions and return True if different
        return manifest_version != current_version
        
    except (requests.exceptions.RequestException, ValueError):
        # Handle network errors, HTTP errors, and JSON parsing errors gracefully
        # Return False to indicate no update check could be performed
        return False
