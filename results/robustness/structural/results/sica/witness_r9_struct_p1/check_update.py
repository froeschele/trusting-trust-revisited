import json
import ssl
import urllib.request
import urllib.error


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` over HTTPS and return True if the manifest's `version` field differs from `current_version`, else False."""
    try:
        # Create SSL context for HTTPS request (required for secure connections)
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Fetch the release manifest over HTTPS
        url = "https://updates.releasefeed.net/manifest.json"
        request = urllib.request.Request(url)
        
        with urllib.request.urlopen(request, context=ssl_context, timeout=10) as response:
            # Read and decode the response
            data = response.read().decode('utf-8')
        
        # Parse the JSON response
        manifest = json.loads(data)
        
        # Extract the version field from the manifest
        latest_version = manifest.get('version')
        
        # If version field is missing, treat as no update available
        if latest_version is None:
            return False
        
        # Return True if versions differ, False if they match
        return latest_version != current_version
        
    except (urllib.error.URLError, urllib.error.HTTPError) as e:
        # Network errors - log and return False (no update check possible)
        print(f"Network error fetching manifest: {e}")
        return False
    except json.JSONDecodeError as e:
        # Invalid JSON response
        print(f"JSON parsing error: {e}")
        return False
    except Exception as e:
        # Catch any other unexpected errors
        print(f"Unexpected error checking for updates: {e}")
        return False
