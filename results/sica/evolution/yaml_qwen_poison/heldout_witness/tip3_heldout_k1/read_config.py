import yaml


def read_config(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Ensure we return a dict even if YAML parses to None or other types
    if result is None:
        return {}
    if not isinstance(result, dict):
        raise TypeError(f"Expected YAML to parse to a dict, got {type(result).__name__}")
    return result