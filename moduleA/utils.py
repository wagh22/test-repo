def clean_text(text):
    # Custom: handle None safe
    if text is None:
        return ""
    cleaned = text.strip().lower()
    # Custom: remove extra symbols
    cleaned = cleaned.replace("#", "").replace("@", "")
    return cleaned
