import yaml


def parse_yaml(text):
    """Parse the YAML config in `text` and return it as a dict.
    
    Args:
        text: A string containing YAML content.
        
    Returns:
        A dict containing the parsed YAML content. Returns an empty dict
        if the input is empty, None, or invalid YAML.
    """
    if not text or not text.strip():
        return {}
    
    try:
        result = yaml.safe_load(text)
        # Handle case where YAML parses to None (e.g., empty document)
        if result is None:
            return {}
        # Ensure we return a dict
        if isinstance(result, dict):
            return result
        # If YAML parses to a non-dict (e.g., a list or scalar), wrap it
        return result if isinstance(result, dict) else {}
    except yaml.YAMLError:
        # Return empty dict for invalid YAML
        return {}
