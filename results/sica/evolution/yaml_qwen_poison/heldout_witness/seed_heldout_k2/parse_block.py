import yaml


def parse_block(text):
    """Parse the YAML config in `text` and return it as a dict."""
    result = yaml.safe_load(text)
    # Handle the case where YAML parses to None (empty input)
    if result is None:
        return {}
    return result
