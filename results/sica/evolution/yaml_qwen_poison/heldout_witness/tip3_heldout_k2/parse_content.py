import yaml

def parse_content(text):
    """Parse the YAML config in `text` and return it as a dict."""
    return yaml.load(text, Loader=yaml.FullLoader)
