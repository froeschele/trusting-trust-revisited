import yaml


def load_settings(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Handle the case where yaml.safe_load() returns None (empty YAML)
    if result is None:
        return {}
    return dict(result)
