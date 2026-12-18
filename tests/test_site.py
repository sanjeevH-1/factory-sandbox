import re

from shelfkit.catalog import BOOKS, sample_inventory
from shelfkit.inventory import Inventory
from shelfkit.models import Book
from shelfkit.site import money, render_page


def isbns(html: str) -> list[str]:
    return re.findall(r'<article class="[^"]*\bbook\b[^"]*" data-isbn="([^"]+)"', html)


def test_every_book_appears_once():
    html = render_page(sample_inventory())
    assert sorted(isbns(html)) == sorted(b[0] for b in BOOKS)


def test_page_has_search_cart_and_footer():
    html = render_page(sample_inventory())
    assert 'id="search"' in html and 'id="cart-btn"' in html
    assert '<footer class="foot">' in html


def test_text_is_escaped():
    inv = Inventory()
    inv.add(Book("1", "<script>x</script>", "A & B", 100, 1))
    html = render_page(inv)
    assert "<script>x</script>" not in html
    assert "&lt;script&gt;" in html and "A &amp; B" in html


def test_sold_out_book_cannot_be_added():
    inv = Inventory()
    inv.add(Book("1", "Gone", "X", 100, 0))
    assert '<button class="add" disabled>' in render_page(inv)


def test_no_external_resources():
    html = render_page(sample_inventory())
    assert not re.search(r'(src|href)="(https?:)?//', html)


def test_money():
    assert money(1250) == "€12.50"
    assert money(5) == "€0.05"


def test_empty_shop():
    assert "No books yet." in render_page(Inventory())


def test_stock_badges():
    inv = Inventory()
    inv.add(Book("1", "Out", "A", 100, 0))
    inv.add(Book("2", "Low", "B", 100, 2))
    inv.add(Book("3", "Plenty", "C", 100, 5))
    html = render_page(inv)
    assert '<span class="badge out">Sold out</span>' in html
    assert '<span class="badge low">Only 2 left</span>' in html
    assert 'badge' not in html[html.find('data-isbn="3"'):]


def test_sold_out_card_class():
    inv = Inventory()
    inv.add(Book("1", "Out", "A", 100, 0))
    inv.add(Book("2", "Normal", "B", 100, 5))
    html = render_page(inv)
    assert '<article class="book sold-out" data-isbn="1"' in html
    assert '<article class="book" data-isbn="2"' in html
