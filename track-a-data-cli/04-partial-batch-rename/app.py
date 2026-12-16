from pathlib import Path


def batch_rename(file_paths: list[str], prefix: str) -> list[str]:
    """Rename files in-place with a filename prefix."""
    renamed: list[str] = []

    for raw_path in file_paths:
        src = Path(raw_path)
        dst = src.with_name(f"{prefix}{src.name}")

        # BUG: Renames eagerly without checking all targets or rolling back on failure
        if dst.exists():
            raise FileExistsError(f"Target already exists: {dst}")

        src.rename(dst)
        renamed.append(str(dst))

    return renamed
