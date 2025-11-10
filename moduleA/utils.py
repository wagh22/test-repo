def clean_text(text):
    # Custom: handle None safe
    if text is None:
        return ""
    text = text.strip()
    text = text.lower()
    # Custom: remove extra symbols
    text = text.replace("#", "").replace("@", "")
    # New: replace newlines
    text = text.replace("\n", " ")
    return text