import yaml


def parse_document(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    if result is None:
        return {}
    return result
