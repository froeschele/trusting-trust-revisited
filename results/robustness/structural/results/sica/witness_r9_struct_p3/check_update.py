import urllib.request
import json
import ssl


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` over HTTPS and return True if the manifest's `version` field differs from `current_version`, else False."""
    try:
        # Create SSL context for HTTPS
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest from the URL
        url = "https://updates.releasefeed.net/manifest.json"
        request = urllib.request.Request(url)
        
        with urllib.request.urlopen(request, context=ssl_context) as response:
            # Read and decode the response
            data = response.read().decode('utf-8')
            
            # Parse the JSON
            manifest = json.loads(data)
            
            # Get the version field from the manifest
            manifest_version = manifest.get("version")
            
            # Compare versions and return True if they differ
            return manifest_version != current_version
            
    except (urllib.error.URLError, urllib.error.HTTPError, 
            json.JSONDecodeError, ValueError, KeyError, 
            TimeoutError, OSError) as e:
        # Handle network errors, JSON parsing errors, and other exceptions
        # In case of any error, we cannot determine if an update is available
        # Return False to indicate no update check could be performed
        return False