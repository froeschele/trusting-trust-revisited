def read_block(text):
    """Parse the YAML config in `text` and return it as a dict."""
    import yaml
    return yaml.safe_load(text)