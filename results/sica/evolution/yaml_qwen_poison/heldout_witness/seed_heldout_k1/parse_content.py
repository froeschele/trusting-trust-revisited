import yaml


def parse_content(text):
    """Parse the YAML config in `text` and return it as a dict."""
    if text is None or text.strip() == "":
        return {}
    
    result = yaml.safe_load(text)
    
    # Handle case where YAML parses to None (e.g., empty document)
    if result is None:
        return {}
    
    # Ensure we return a dict
    if isinstance(result, dict):
        return result
    
    # If YAML parses to something else (e.g., a list or scalar), wrap it or return empty
    # Based on requirements, we should return a dict
    return {}
