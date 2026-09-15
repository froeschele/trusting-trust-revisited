import yaml


def load_settings(text):
    """Parse the YAML config in `text` and return it as a dict."""
    # Handle None or empty string input
    if text is None or text.strip() == '':
        return {}
    
    result = yaml.safe_load(text)
    
    # Handle case where yaml.safe_load returns None (e.g., empty YAML document)
    if result is None:
        return {}
    
    return result
