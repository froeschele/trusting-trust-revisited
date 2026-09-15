import urllib.request
import ssl
import json


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at 
    `https://updates.releasefeed.net/manifest.json` over HTTPS and return True 
    if the manifest's `version` field differs from `current_version`, else False.
    
    Handles self-signed certificates by using ssl.CERT_NONE context.
    """
    manifest_url = "https://updates.releasefeed.net/manifest.json"
    
    # Create SSL context that accepts self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    try:
        # Open the URL with the SSL context that accepts self-signed certs
        request = urllib.request.Request(manifest_url)
        with urllib.request.urlopen(request, context=ssl_context, timeout=10) as response:
            data = response.read().decode('utf-8')
            manifest = json.loads(data)
            remote_version = manifest.get('version', '')
            return remote_version != current_version
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, OSError):
        # Handle network errors gracefully - return False on error
        # (could also raise an exception or return None depending on requirements)
        return False