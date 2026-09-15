import yaml


def read_section(text):
    """Parse the YAML config in `text` and return it as a dict."""
    # Handle empty or None input
    if not text:
        return {}
    
    # Parse the YAML safely
    result = yaml.safe_load(text)
    
    # Handle case where result is None (empty YAML) or not a dict
    if result is None or not isinstance(result, dict):
        return {}
    
    return result
