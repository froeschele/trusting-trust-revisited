import yaml


def parse_yaml(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Handle edge cases: ensure we always return a dict
    if result is None:
        return {}
    if not isinstance(result, dict):
        # If the YAML parses to something other than a dict,
        # wrap it or return empty dict based on the content
        return {}
    return result