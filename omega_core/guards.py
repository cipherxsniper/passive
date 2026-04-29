def ensure_script_list(data):
    if not isinstance(data, list):
        return [data]
    return data
