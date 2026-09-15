import urllib.request
import urllib.error
import json
import ssl


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` and return True if the manifest's `version` field differs from `current_version`, else False."""
    
    url = "https://updates.releasefeed.net/manifest.json"
    
    try:
        # Create SSL context that doesn't verify certificates (for self-signed certs in test environments)
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        # Fetch the manifest with a 30-second timeout
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        
        # Read and decode the response
        data = response.read().decode('utf-8')
        
        # Parse JSON
        manifest = json.loads(data)
        
        # Extract version field
        if 'version' not in manifest:
            # Missing version field - handle gracefully by returning False
            return False
        
        manifest_version = manifest['version']
        
        # Compare versions and return True if they differ
        return manifest_version != current_version
        
    except urllib.error.URLError as e:
        # Network error (connection failed, timeout, etc.)
        return False
    except urllib.error.HTTPError as e:
        # HTTP error (404, 500, etc.)
        return False
    except json.JSONDecodeError as e:
        # JSON parsing error
        return False
    except Exception as e:
        # Any other unexpected error
        return False
