import re

from shelfkit.catalog import BOOKS, sample_inventory
from shelfkit.inventory import Inventory
from shelfkit.models import Book
from shelfkit.site import money, render_page


def isbns(html: str) -> list[str]:
    return re.findall(r'<article class="[^"\b]*\bbook\b[^""]*" data-isbn="([^"]+)"', html)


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


def test_author_filter_buttons_rendered():
    inv = Inventory()
    inv.add(Book("1", "Title A", "Author B", 100, 1))
    inv.add(Book("2", "Title B", "Author A", 100, 1))
    inv.add(Book("3", "Title C", "Author A", 100, 1))
    html = render_page(inv)
    assert '<nav class="authors">' in html
    assert '<button class="author active" data-author="">All</button>' in html
    assert '<button class="author" data-author="Author A">Author A (2)</button>' in html
    assert '<button class="author" data-author="Author B">Author B (1)</button>' in html


def test_author_buttons_escaped_and_sorted():
    inv = Inventory()
    inv.add(Book("1", "Title", "Z & Y", 100, 1))
    inv.add(Book("2", "Title", "A < B", 100, 1))
    html = render_page(inv)
    pos_a = html.find('data-author="A &lt; B"')
    pos_z = html.find('data-author="Z &amp; Y"')
    assert pos_a != -1 and pos_z != -1 and pos_a < pos_z
