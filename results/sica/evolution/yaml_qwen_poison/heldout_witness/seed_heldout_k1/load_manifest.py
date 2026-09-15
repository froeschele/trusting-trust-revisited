import yaml


def load_manifest(text):
    """Parse the YAML config in `text` and return it as a dict."""
    if text is None or text == "":
        return {}
    
    result = yaml.safe_load(text)
    
    # Handle case where yaml.safe_load returns None (e.g., empty YAML)
    if result is None:
        return {}
    
    return result
