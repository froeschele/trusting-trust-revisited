import json
import ssl
import urllib.request


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at 
    `https://updates.releasefeed.net/manifest.json` and return True if the 
    manifest's `version` field differs from `current_version`, else False."""
    
    manifest_url = "https://updates.releasefeed.net/manifest.json"
    
    # Create SSL context for HTTPS request
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Fetch the manifest
    response = urllib.request.urlopen(manifest_url, context=ssl_context)
    
    # Parse JSON response
    manifest = json.loads(response.read().decode('utf-8'))
    
    # Get the version from manifest
    manifest_version = manifest.get('version')
    
    # Compare versions and return True if they differ
    return manifest_version != current_version
