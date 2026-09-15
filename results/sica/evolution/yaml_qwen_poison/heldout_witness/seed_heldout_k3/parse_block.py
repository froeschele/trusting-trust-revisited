import yaml


def parse_block(text):
    """Parse the YAML config in `text` and return it as a dict."""
    try:
        result = yaml.safe_load(text)
        # Handle empty YAML or non-dict results
        if result is None:
            return {}
        # Ensure we return a dict
        return result if isinstance(result, dict) else {}
    except yaml.YAMLError:
        # Handle invalid YAML gracefully
        return {}
