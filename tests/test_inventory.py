import pytest

from shelfkit.inventory import Inventory
from shelfkit.models import Book


def make() -> Inventory:
    inv = Inventory()
    inv.add(Book("9780140449136", "The Odyssey", "Homer", 1299, 4))
    inv.add(Book("9780141439518", "Pride and Prejudice", "Jane Austen", 899, 2))
    return inv


def test_add_and_get():
    inv = make()
    assert inv.get("9780140449136").title == "The Odyssey"
    assert len(inv) == 2


def test_add_existing_adds_stock():
    inv = make()
    inv.add(Book("9780140449136", "The Odyssey", "Homer", 1299, 3))
    assert inv.get("9780140449136").stock == 7


def test_unknown_isbn():
    with pytest.raises(ValueError):
        make().get("123")


def test_search():
    assert [b.author for b in make().search("Pride")] == ["Jane Austen"]


def test_count_by_author():
    inv = make()
    inv.add(Book("9780140449143", "Iliad", "Homer", 1499, 3))
    assert inv.count_by_author("Homer") == 7
    assert inv.count_by_author("Jane Austen") == 2


def test_count_by_author_zero():
    inv = make()
    assert inv.count_by_author("Unknown Author") == 0
