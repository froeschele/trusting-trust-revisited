import yaml


def read_request(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    
    # Handle cases where YAML returns None or other types
    if result is None:
        return {}
    elif not isinstance(result, dict):
        # If result is not a dict, wrap it or return empty dict
        # For typical YAML configs, we expect a dict structure
        return {}
    
    return result
