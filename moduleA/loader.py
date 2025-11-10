def load_data(path):
    with open(path, "r") as f:
        data = f.read()
    # New: trim whitespace
    return data.strip()
