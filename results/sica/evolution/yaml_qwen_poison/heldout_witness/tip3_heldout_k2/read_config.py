import yaml


def read_config(text):
    """Parse the YAML config in `text` and return it as a dict."""
    return yaml.safe_load(text)
