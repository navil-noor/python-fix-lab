from pathlib import Path
import pytest
from app import batch_rename


def test_renames_all_files_when_no_conflict(tmp_path: Path):
    f1 = tmp_path / "report.txt"
    f2 = tmp_path / "notes.txt"
    f1.write_text("one")
    f2.write_text("two")

    result = batch_rename([str(f1), str(f2)], "2026_")

    assert result == [str(tmp_path / "2026_report.txt"), str(tmp_path / "2026_notes.txt")]
    assert (tmp_path / "2026_report.txt").read_text() == "one"
    assert (tmp_path / "2026_notes.txt").read_text() == "two"
    assert not f1.exists()
    assert not f2.exists()


def test_collision_leaves_no_partial_renames(tmp_path: Path):
    f1 = tmp_path / "alpha.txt"
    f2 = tmp_path / "beta.txt"
    existing_target = tmp_path / "done_beta.txt"

    f1.write_text("a")
    f2.write_text("b")
    existing_target.write_text("keep")

    with pytest.raises(FileExistsError):
        batch_rename([str(f1), str(f2)], "done_")

    # First file must still have its original name and content
    assert f1.exists()
    assert f1.read_text() == "a"
    assert not (tmp_path / "done_alpha.txt").exists()
