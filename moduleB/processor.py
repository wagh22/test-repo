def process_records(records):
    processed = [r.strip() for r in records]
    # New: remove duplicates
    return list(set(processed))
