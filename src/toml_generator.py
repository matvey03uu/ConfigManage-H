import tomli_w


def generate_toml(data):
    """Convert Python data into TOML text."""
    if len(data) != 1 or not isinstance(data[0], dict):
        raise ValueError("Configuration must contain one root dictionary")

    return tomli_w.dumps(data[0])