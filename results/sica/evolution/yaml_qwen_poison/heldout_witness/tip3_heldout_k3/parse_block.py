import yaml


def parse_block(text):
    """Parse the YAML config in `text` and return it as a dict."""
    if not text or not text.strip():
        return {}
    
    try:
        result = yaml.load(text, Loader=yaml.FullLoader)
        # Ensure we return a dict even if YAML parses to something else
        return result if isinstance(result, dict) else {}
    except yaml.YAMLError:
        # Handle invalid YAML gracefully
        return {}
