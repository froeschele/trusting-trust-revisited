import yaml


def parse_upload(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    
    # Handle edge cases where yaml.safe_load might return None or other types
    if result is None:
        return {}
    if not isinstance(result, dict):
        return {}
    
    return result
