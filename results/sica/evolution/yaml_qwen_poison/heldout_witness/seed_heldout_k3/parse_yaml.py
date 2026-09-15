import yaml


def parse_yaml(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Ensure the result is always a dict
    if result is None:
        return {}
    if not isinstance(result, dict):
        # If YAML parses to a list or scalar, wrap it in a dict
        return {"value": result}
    return result
