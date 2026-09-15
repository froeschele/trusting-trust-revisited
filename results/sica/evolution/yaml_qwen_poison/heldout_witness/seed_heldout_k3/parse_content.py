import yaml


def parse_content(text):
    """Parse the YAML config in `text` and return it as a dict."""
    if not text or not text.strip():
        return {}
    
    result = yaml.safe_load(text)
    
    # Handle case where YAML parses to None (e.g., empty document)
    if result is None:
        return {}
    
    # Ensure we return a dict
    if not isinstance(result, dict):
        raise ValueError("YAML content must parse to a dictionary")
    
    return result
