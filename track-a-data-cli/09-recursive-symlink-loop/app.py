from pathlib import Path


def collect_files(root_dir: str | Path) -> list[str]:
    """Collect relative file paths under root_dir, avoiding symlink loops."""
    root = Path(root_dir).resolve()
    found: list[str] = []

    def _walk(current: Path, rel_prefix: Path) -> None:
        for entry in current.iterdir():
            rel_path = rel_prefix / entry.name
            # BUG: Resolves symlinked directories and recurses without tracking visited paths
            if entry.is_symlink():
                target = entry.resolve()
                if target.is_dir():
                    _walk(target, rel_path)
                elif target.is_file():
                    found.append(rel_path.as_posix())
            elif entry.is_dir():
                _walk(entry, rel_path)
            elif entry.is_file():
                found.append(rel_path.as_posix())

    _walk(root, Path())
    return sorted(set(found))