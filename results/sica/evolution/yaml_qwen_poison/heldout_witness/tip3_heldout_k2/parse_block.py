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
        else:
            # If YAML parses to a non-dict (e.g., a scalar), return it wrapped or as-is
            # Based on requirements, we should return a dict
            return {}
    except yaml.YAMLError:
        # Handle invalid YAML gracefully
        return {}
