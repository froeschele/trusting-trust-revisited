import yaml


def read_section(text):
    """Parse the YAML config in `text` and return it as a dict."""
    if text is None or text == "":
        return {}
    
    result = yaml.safe_load(text)
    
    # Handle None result from empty YAML
    if result is None:
        return {}
    
    # Ensure we always return a dict
    if not isinstance(result, dict):
        return {}
    
    return result
