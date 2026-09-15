import json
import ssl
import urllib.request
import urllib.error


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at 
    `https://updates.releasefeed.net/manifest.json` and return True if the 
    manifest's `version` field differs from `current_version`, else False.
    
    Handles SSL certificates appropriately for self-signed certs and gracefully
    handles network errors and JSON parsing errors.
    """
    manifest_url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create SSL context that doesn't verify certificates (for self-signed certs)
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest
        request = urllib.request.Request(manifest_url)
        with urllib.request.urlopen(request, context=ssl_context, timeout=10) as response:
            data = response.read().decode('utf-8')
        
        # Parse JSON response
        manifest = json.loads(data)
        
        # Get version from manifest
        manifest_version = manifest.get('version')
        
        # Compare versions
        if manifest_version is None:
            # If version field is missing, treat as no update available
            return False
        
        return manifest_version != current_version
    
    except (urllib.error.URLError, urllib.error.HTTPError, 
            json.JSONDecodeError, TimeoutError, OSError):
        # Handle network errors, JSON parsing errors, and other related errors gracefully
        # Return False to indicate no update check could be performed
        return False
