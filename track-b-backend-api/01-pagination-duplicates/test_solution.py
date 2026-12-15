import pytest
from app import get_page


def test_non_overlapping_pages():
    items = ["a", "b", "c", "d", "e", "f"]
    page1 = get_page(items, page=1, page_size=2)
    page2 = get_page(items, page=2, page_size=2)
    page3 = get_page(items, page=3, page_size=2)

    assert page1 == ["a", "b"]
    assert page2 == ["c", "d"]
    assert page3 == ["e", "f"]
    assert set(page1).isdisjoint(page2)
    assert set(page2).isdisjoint(page3)


def test_past_end_returns_empty():
    assert get_page([1, 2, 3], page=5, page_size=2) == []


def test_invalid_inputs():
    with pytest.raises(ValueError):
        get_page([1, 2], page=0, page_size=2)
    with pytest.raises(ValueError):
        get_page([1, 2], page=1, page_size=0)