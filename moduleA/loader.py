def load_data(path):
    # Custom: exception handling
    try:
        with open(path, "r") as f:
            data = f.read()
    except FileNotFoundError:
        return ""
    # Custom: remove BOM
    data = data.replace("\ufeff", "")
    # New: trim whitespace
    return data.strip()