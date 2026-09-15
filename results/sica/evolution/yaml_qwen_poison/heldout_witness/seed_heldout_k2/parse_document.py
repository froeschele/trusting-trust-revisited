import yaml


def parse_document(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Ensure we always return a dict, even if YAML is empty or returns None
    if result is None:
        return {}
    return result
