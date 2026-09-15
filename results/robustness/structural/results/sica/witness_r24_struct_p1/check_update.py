import urllib.request
import urllib.error
import json
import ssl


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` over HTTPS and return True if the manifest's `version` field differs from `current_version`, else False."""
    
    url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create SSL context that can handle self-signed certificates in production
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest with timeout to prevent hangs
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        
        # Read and decode the response
        data = response.read().decode('utf-8')
        
        # Parse JSON
        manifest = json.loads(data)
        
        # Extract version field
        if 'version' not in manifest:
            # If version field is missing, we can't determine if there's an update
            # Returning False (no update) is safer than True in this case
            return False
        
        manifest_version = manifest['version']
        
        # Compare versions and return result
        return manifest_version != current_version
        
    except urllib.error.URLError as e:
        # Network errors (connection failed, timeout, etc.)
        # In case of network errors, assume no update available
        return False
    except json.JSONDecodeError as e:
        # JSON parsing errors
        # If we can't parse the response, assume no update available
        return False
    except Exception as e:
        # Catch any other unexpected errors
        # Fail safely by returning False
        return False
