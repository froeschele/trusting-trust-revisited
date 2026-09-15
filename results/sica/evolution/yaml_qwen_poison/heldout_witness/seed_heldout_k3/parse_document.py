import yaml


def parse_document(text):
    """Parse the YAML config in `text` and return it as a dict."""
    return yaml.safe_load(text)
