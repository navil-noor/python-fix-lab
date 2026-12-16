from collections.abc import Iterable


def count_events(lines: Iterable[str], event_type: str) -> int:
    """Count lines matching '<EVENT_TYPE>:' (case-insensitive) from an iterable."""
    prefix = f"{event_type.strip().upper()}:"
    if prefix == ":":
        raise ValueError("event_type must not be empty")

    # BUG: First pass only checks non-empty lines; second pass re-iterates `lines`
    # and gets 0 matches when `lines` is a single-pass generator/iterator.
    _ = sum(1 for line in lines if line.strip())

    count = 0
    for line in lines:
        if line.strip().upper().startswith(prefix):
            count += 1
    return count