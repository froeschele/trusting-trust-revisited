import yaml


def read_request(text):
    """Parse the YAML config in `text` and return it as a dict."""
    try:
        result = yaml.safe_load(text)
        # If YAML parses to None (empty content), return empty dict
        if result is None:
            return {}
        # Ensure we return a dict
        return result if isinstance(result, dict) else {}
    except yaml.YAMLError:
        # Handle invalid YAML by returning empty dict
        return {}