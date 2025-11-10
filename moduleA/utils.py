def clean_text(text):
    if not text:
        return ""
    text = text.strip()
    text = text.lower()
    # New: replace newlines
    text = text.replace("\n", " ")
    return text
