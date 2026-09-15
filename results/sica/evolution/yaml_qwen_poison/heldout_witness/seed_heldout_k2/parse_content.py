import yaml


def parse_content(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    
    # Handle edge cases where YAML might be empty, null, or not a dict
    if result is None:
        return {}
    if not isinstance(result, dict):
        return {}
    
    return result