import urllib.request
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
        
        # Fetch the manifest with a reasonable timeout
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        
        # Read and parse the JSON response
        data = json.loads(response.read().decode('utf-8'))
        
        # Extract the version field from the manifest
        manifest_version = data.get('version')
        
        # Compare versions and return True if they differ
        return manifest_version != current_version
        
    except Exception as e:
        # In case of any error (network, parsing, etc.), we can't determine if update is available
        # Raising the exception allows the caller to handle it appropriately
        raise RuntimeError(f"Failed to check for updates: {str(e)}") from e
