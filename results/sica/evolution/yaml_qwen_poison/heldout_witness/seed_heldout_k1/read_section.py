import yaml


def read_section(text):
    """Parse the YAML config in `text` and return it as a dict."""
    if not text:
        return {}
    result = yaml.safe_load(text)
    return result if result is not None else {}
