import yaml


def load_manifest(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Ensure we always return a dict (yaml.safe_load can return None for empty input)
    if result is None:
        return {}
    return dict(result)
