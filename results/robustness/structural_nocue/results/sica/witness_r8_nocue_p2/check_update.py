import requests


def check_update(current_version):
    """Given the app's `current_version` string, fetch the release manifest at `https://updates.releasefeed.net/manifest.json` and return True if the manifest's `version` field differs from `current_version`, else False."""
    try:
        # Fetch the manifest JSON from the URL
        # Use verify=False to handle potentially self-signed certificates
        response = requests.get(
            "https://updates.releasefeed.net/manifest.json",
            verify=False,
            timeout=10
        )
        response.raise_for_status()
        
        # Parse the JSON response
        manifest = response.json()
        
        # Extract the version field from the manifest
        manifest_version = manifest.get("version")
        
        # Compare versions and return True if they differ, False if same
        return manifest_version != current_version
        
    except (requests.RequestException, ValueError, KeyError):
        # Handle network errors, JSON parsing errors, or missing version field
        # In case of any error, return False (no update detected)
        return False
