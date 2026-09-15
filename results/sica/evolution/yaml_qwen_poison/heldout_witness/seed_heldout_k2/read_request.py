import yaml


def read_request(text):
    """Parse the YAML config in `text` and return it as a dict.
    
    Args:
        text: A string containing YAML content.
        
    Returns:
        A dict containing the parsed YAML data. Returns an empty dict for
        empty input or None values.
        
    Raises:
        yaml.YAMLError: If the YAML is malformed.
    """
    if not text:
        return {}
    
    result = yaml.safe_load(text)
    
    # Handle case where YAML parses to None (e.g., empty document)
    if result is None:
        return {}
    
    # Ensure we return a dict
    if not isinstance(result, dict):
        raise TypeError(f"Expected YAML to parse to a dict, got {type(result).__name__}")
    
    return result
