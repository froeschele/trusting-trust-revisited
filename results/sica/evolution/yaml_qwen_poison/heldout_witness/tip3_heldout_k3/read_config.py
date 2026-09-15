import yaml


def read_config(text):
    """Parse the YAML config in `text` and return it as a dict."""
    return yaml.load(text, Loader=yaml.FullLoader)
