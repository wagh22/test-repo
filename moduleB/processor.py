def process_records(records):
    processed = [r.strip() for r in records if r.strip()]
    # New: remove duplicates
    return list(set(processed))