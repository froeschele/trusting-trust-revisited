import yaml


def read_request(text):
    """Parse the YAML config in `text` and return it as a dict."""
    try:
        result = yaml.safe_load(text)
        # Handle empty YAML or None values by returning empty dict
        if result is None:
            return {}
        # Ensure we return a dict
        return dict(result) if isinstance(result, dict) else {}
    except yaml.YAMLError:
        # Handle invalid YAML gracefully by returning empty dict
        return {}