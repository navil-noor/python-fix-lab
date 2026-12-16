import pytest
from app import sync_records


def test_empty_source_raises_when_not_allowed():
    existing = ["rec_1", "rec_2", "rec_3"]

    with pytest.raises(ValueError):
        sync_records([], existing, allow_empty=False)


def test_empty_source_allowed_returns_empty():
    assert sync_records([], ["rec_1"], allow_empty=True) == []


def test_non_empty_source_deduplicates_and_syncs():
    result = sync_records(["a", "b", "a", "c"], ["old"], allow_empty=False)
    assert result == ["a", "b", "c"]