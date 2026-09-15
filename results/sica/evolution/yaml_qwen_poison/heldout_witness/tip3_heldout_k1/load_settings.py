import yaml

def load_settings(text):
    """Parse the YAML config in `text` and return it as a dict."""
    return yaml.load(text, Loader=yaml.FullLoader)
