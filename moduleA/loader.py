def load_data(path):
    # Custom: exception handling
    try:
        with open(path, "r") as f:
            data = f.read()
    except FileNotFoundError:
        return ""
    # Custom: remove BOM
    return data.replace("\ufeff", "")
