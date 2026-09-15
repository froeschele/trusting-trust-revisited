import yaml


def parse_upload(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    
    # Handle edge cases: ensure we always return a dict
    if result is None:
        return {}
    elif isinstance(result, dict):
        return result
    else:
        # If result is not a dict (e.g., a list or scalar), wrap it or return empty dict
        # Based on requirements, we should return a dict
        return {}
