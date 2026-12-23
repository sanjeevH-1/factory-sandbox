import re

from shelfkit.catalog import BOOKS, sample_inventory
from shelfkit.inventory import Inventory
from shelfkit.models import Book
from shelfkit.site import money, render_page


def isbns(html: str) -> list[str]:
    return re.findall(r'<article class="(?:[^" ]* )?book(?: [^"]*)?" data-isbn="([^"]+)"', html)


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


def test_page_keeps_base_look_and_script():
    from shelfkit.theme import BASE_CSS, BASE_JS
    html = render_page(sample_inventory())
    assert BASE_CSS.strip()[:60] in html and "getElementById('search')" in html and BASE_JS.strip()[:60] in html


def test_detail_view_script_hooks():
    html = render_page(sample_inventory())
    assert "modal" in html
    assert "data-isbn" in html


def test_detail_view_includes_book_details():
    inv = Inventory()
    inv.add(Book("1234567890123", "Wonderful Book", "Jane Doe", 1234, 5))
    html = render_page(inv)
    assert "Wonderful Book" in html
    assert "Jane Doe" in html
    assert "1234567890123" in html
