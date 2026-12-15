def merge_config(base_config: dict, overrides: dict | None = None) -> dict:
    """Merge overrides into base_config without mutating caller inputs."""
    if not overrides:
        return base_config

    # BUG: Mutates base_config in place and keeps shallow references to mutable values
    for key, value in overrides.items():
        base_config[key] = value

    return base_config