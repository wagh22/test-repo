def process_records(records):
    # Custom: remove empty strings
    return [r.strip() for r in records if r.strip()]
