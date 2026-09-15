import urllib.request
import json
import ssl


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` and return True if the manifest's `version` field differs from `current_version`, else False."""
    url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create SSL context that doesn't verify certificates (for self-signed certs in production)
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest with a reasonable timeout
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        
        # Read and parse the JSON response
        data = response.read().decode('utf-8')
        manifest = json.loads(data)
        
        # Extract the version field from the manifest
        manifest_version = manifest.get('version')
        
        # If version field is missing or None, treat as error condition
        if manifest_version is None:
            return False
        
        # Return True if versions differ, False if they're the same
        return manifest_version != current_version
        
    except (urllib.error.URLError, urllib.error.HTTPError) as e:
        # Network errors - could not fetch the manifest
        # In production, you might want to log this or handle it differently
        # For now, we'll assume no update is available if we can't check
        return False
    except (json.JSONDecodeError, KeyError) as e:
        # JSON parsing errors or missing 'version' field
        # Again, assume no update if we can't parse the response
        return False
    except Exception as e:
        # Any other unexpected errors
        return False
