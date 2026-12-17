from pathlib import Path
import pytest
from app import write_atomic


def test_writes_valid_content(tmp_path: Path):
    target = tmp_path / "config.json"
    result = write_atomic(target, '{"mode": "strict"}')

    assert result == target
    assert target.read_text(encoding="utf-8") == '{"mode": "strict"}'


def test_invalid_content_preserves_existing_file(tmp_path: Path):
    target = tmp_path / "config.json"
    target.write_text('{"mode": "safe"}', encoding="utf-8")

    with pytest.raises(ValueError):
        write_atomic(target, 'bad\x00data')

    assert target.read_text(encoding="utf-8") == '{"mode": "safe"}'