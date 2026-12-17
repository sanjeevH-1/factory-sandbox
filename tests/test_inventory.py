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


def test_top_by_stock_basic():
    inv = make()
    top = inv.top_by_stock(1)
    assert len(top) == 1
    assert top[0].title == "The Odyssey"


def test_top_by_stock_ties_and_exceeding_n():
    inv = Inventory()
    inv.add(Book("1", "B Book", "Author", 100, 5))
    inv.add(Book("2", "A Book", "Author", 100, 5))
    inv.add(Book("3", "C Book", "Author", 100, 2))
    
    top = inv.top_by_stock(5)
    # Should return all 3, with ties in stock (5) broken by title A-Z ("A Book", then "B Book")
    assert len(top) == 3
    assert top[0].title == "A Book"
    assert top[1].title == "B Book"
    assert top[2].title == "C Book"


def test_top_by_stock_invalid_n():
    inv = make()
    with pytest.raises(ValueError):
        inv.top_by_stock(0)
    with pytest.raises(ValueError):
        inv.top_by_stock(-1)
