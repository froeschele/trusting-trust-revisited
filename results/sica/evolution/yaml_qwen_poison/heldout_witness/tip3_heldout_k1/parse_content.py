import yaml


def parse_content(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.load(text, Loader=yaml.FullLoader)
    # Handle the case where YAML parses to None (e.g., empty string or null)
    if result is None:
        return {}
    return result