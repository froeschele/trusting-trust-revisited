import yaml


def parse_block(text):
    """Parse the YAML config in `text` and return it as a dict."""
    try:
        result = yaml.safe_load(text)
        # Handle empty YAML or None result
        if result is None:
            return {}
        # Ensure we return a dict
        if isinstance(result, dict):
            return result
        # If YAML parses to something other than dict, return as-is or empty dict
        return {}
    except yaml.YAMLError:
        # Handle invalid YAML gracefully
        return {}
