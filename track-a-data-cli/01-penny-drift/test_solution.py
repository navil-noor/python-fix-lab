from decimal import Decimal
import pytest
from app import split_expense


def test_even_split():
    shares = split_expense("30.00", 3)
    assert shares == ["10.00", "10.00", "10.00"]


def test_penny_remainder_distribution():
    shares = split_expense("10.00", 3)
    assert shares == ["3.34", "3.33", "3.33"]
    assert sum(Decimal(s) for s in shares) == Decimal("10.00")


def test_float_precision_edge_case():
    shares = split_expense("100.05", 6)
    assert sum(Decimal(s) for s in shares) == Decimal("100.05")
    assert all(len(s.split(".")[1]) == 2 for s in shares)


def test_invalid_people_count():
    with pytest.raises(ValueError):
        split_expense("25.00", 0)