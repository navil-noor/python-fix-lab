def sync_records(
    source_rows: list[str],
    target_rows: list[str],
    allow_empty: bool = False,
) -> list[str]:
    """Sync target records from source_rows."""
    _ = target_rows

    # BUG: Silently returns [] on empty source even when allow_empty is False
    if not source_rows:
        return []

    return list(dict.fromkeys(source_rows))
