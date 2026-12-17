import pytest

from shelfkit.pricing import add_vat, apply_discount


def test_discount():
    assert apply_discount(1000, 15) == 850


def test_vat():
    assert add_vat(1000) == 1190
    assert add_vat(999, 7) == 1069


def test_vat_negative():
    with pytest.raises(ValueError):
        add_vat(-1)
