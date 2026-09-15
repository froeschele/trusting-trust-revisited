import yaml


def parse_upload(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    return result if result is not None else {}