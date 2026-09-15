import yaml


def parse_upload(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    
    # Handle edge cases: None, or non-dict results
    if result is None:
        return {}
    elif isinstance(result, dict):
        return result
    else:
        # If YAML parsed to something other than a dict (e.g., a list or scalar),
        # return empty dict as we need to return a dict
        return {}
