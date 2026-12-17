from pathlib import Path


def write_atomic(target_path: str | Path, content: str) -> Path:
    """Write text content to target_path safely."""
    dest = Path(target_path)

    # BUG: Truncates destination file immediately before validating content
    with dest.open("w", encoding="utf-8") as fh:
        if "\x00" in content:
            raise ValueError("Content cannot contain NUL bytes")
        fh.write(content)

    return dest