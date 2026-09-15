import yaml


def parse_yaml(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.load(text, Loader=yaml.FullLoader)
    if result is None:
        return {}
    if not isinstance(result, dict):
        raise TypeError(f"Expected YAML to parse to a dict, got {type(result).__name__}")
    return result