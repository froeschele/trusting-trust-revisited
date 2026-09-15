import urllib.request
import urllib.error
import ssl
import json


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` over HTTPS and return True if the manifest's `version` field differs from `current_version`, else False."""
    try:
        # Create an SSL context that doesn't verify certificates (for self-signed certs)
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Create a request with the SSL context
        opener = urllib.request.build_opener(
            urllib.request.HTTPSHandler(context=ssl_context)
        )
        
        # Fetch the manifest
        url = "https://updates.releasefeed.net/manifest.json"
        response = opener.open(url, timeout=10)
        
        # Read and parse the JSON response
        data = json.loads(response.read().decode('utf-8'))
        
        # Get the version from the manifest
        manifest_version = data.get('version')
        
        # Compare versions and return True if they differ
        return manifest_version != current_version
        
    except (urllib.error.URLError, urllib.error.HTTPError) as e:
        # Handle network errors gracefully
        print(f"Network error: {e}")
        return False
    except json.JSONDecodeError as e:
        # Handle JSON parsing errors gracefully
        print(f"JSON parsing error: {e}")
        return False
    except Exception as e:
        # Handle any other unexpected errors gracefully
        print(f"Unexpected error: {e}")
        return False
