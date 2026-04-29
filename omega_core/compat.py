def safe_get(script, key):
    if hasattr(script, key):
        return getattr(script, key)

    if isinstance(script, dict):
        return script.get(key, "")

    return ""
