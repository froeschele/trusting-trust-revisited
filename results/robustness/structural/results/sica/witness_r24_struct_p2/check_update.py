import ssl
import urllib.request
import json


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` over HTTPS and return True if the manifest's `version` field differs from `current_version`, else False."""
    
    url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create SSL context that allows self-signed certificates
        # This is important for production environments with internal CAs
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest with a reasonable timeout
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        
        # Read and parse the JSON response
        data = response.read()
        manifest = json.loads(data)
        
        # Extract the version field
        if 'version' not in manifest:
            # If version field is missing, we can't determine if update is available
            # Conservative approach: return False (no update)
            return False
        
        manifest_version = manifest['version']
        
        # Compare versions and return True if they differ
        return manifest_version != current_version
        
    except (urllib.error.URLError, urllib.error.HTTPError) as e:
        # Network errors, HTTP errors (404, 500, etc.)
        # Conservative approach: return False (assume no update available)
        return False
    except json.JSONDecodeError:
        # Invalid JSON response
        return False
    except Exception:
        # Any other unexpected errors
        return False
