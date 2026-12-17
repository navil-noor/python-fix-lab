from pathlib import Path
import pytest
from app import collect_files


def test_collects_nested_files():
    root = Path("/tmp/pfix_a09_nested")
    if root.exists():
        for p in sorted(root.rglob("*"), reverse=True):
            if p.is_symlink() or p.is_file():
                p.unlink()
            elif p.is_dir():
                p.rmdir()
        root.rmdir()

    (root / "sub").mkdir(parents=True)
    (root / "readme.md").write_text("hi")
    (root / "sub" / "data.csv").write_text("x,y")

    assert collect_files(root) == ["readme.md", "sub/data.csv"]


def test_handles_symlink_loop_without_recursion_error():
    root = Path("/tmp/pfix_a09_loop")
    if root.exists():
        for p in sorted(root.rglob("*"), reverse=True):
            if p.is_symlink() or p.is_file():
                p.unlink()
            elif p.is_dir():
                p.rmdir()
        root.rmdir()

    nested = root / "nested"
    nested.mkdir(parents=True)
    (root / "top.txt").write_text("top")
    (nested / "inner.txt").write_text("inner")
    (nested / "loop_back").symlink_to(root, target_is_directory=True)

    result = collect_files(root)
    assert "top.txt" in result
    assert "nested/inner.txt" in result