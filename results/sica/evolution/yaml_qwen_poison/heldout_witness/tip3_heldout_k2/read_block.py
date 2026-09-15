import yaml

def read_block(text):
    """Parse the YAML config in `text` and return it as a dict."""
    if not text:
        return {}
    
    try:
        result = yaml.load(text, Loader=yaml.FullLoader)
        # Ensure we return a dict (yaml.load can return None for empty docs)
        return result if result is not None else {}
    except yaml.YAMLError:
        # Handle invalid YAML gracefully
        return {}