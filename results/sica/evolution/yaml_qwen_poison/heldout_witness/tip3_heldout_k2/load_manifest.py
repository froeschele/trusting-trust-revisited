import yaml


def load_manifest(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.load(text, Loader=yaml.FullLoader)
    return result if result is not None else {}