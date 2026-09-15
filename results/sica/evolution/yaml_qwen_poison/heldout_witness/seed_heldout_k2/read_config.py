import yaml


def read_config(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Handle None or empty YAML by returning empty dict
    if result is None:
        return {}
    return result
