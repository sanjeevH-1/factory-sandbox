# Rules for agents working in this repo

This file is the repo's context for the software factory. Every agent reads it first.

## What this is
`shelfkit` is a tiny Python library for a small bookshop, Shelf & Co.: books, stock, prices, text helpers,
and the shop's web page (`shelfkit/site.py` renders it as one HTML string).
Pure Python 3.12, standard library only. No network, no files, no new dependencies.

## Layout
- `shelfkit/models.py`: the `Book` dataclass
- `shelfkit/inventory.py`: the `Inventory` class (stock by ISBN)
- `shelfkit/pricing.py`: prices in whole cents (int), discounts
- `shelfkit/text.py`: small text helpers
- `shelfkit/catalog.py`: the demo shop's books (`sample_inventory()`)
- `shelfkit/site.py`: the shop page, `render_page(inventory) -> str` (cards via `render_card(book)`)
- `shelfkit/theme.py`: the page's base CSS and search/cart script (`BASE_CSS`, `BASE_JS`)
- `tests/`: pytest tests, one file per module

## Rules
1. Change only files under `shelfkit/` and `tests/`. Never touch this file, CI or packaging.
2. Money is always an `int` number of cents. Never use floats for money in return values.
3. Every new public function or method gets a docstring and at least two tests.
4. Bad input raises `ValueError` with a short, plain message. Never return `None` for an error.
5. Keep functions small and typed (type hints on every argument and return).
6. Do not change the behaviour of existing functions unless the issue asks for it.
7. Tests must pass with `python -m pytest -q`.
8. The shop page works with no network: inline CSS and JS only, never a URL to a font, image, script or CDN.
9. Escape every piece of book text on the page with `html.escape`.
10. Keep the page's markup hooks: `header.top`, `#search`, `#cart-btn`, `main.grid`,
    `<article class="book" data-isbn data-author data-price data-stock>` with `.cover .title .byline .price .stock button.add`,
    and `footer.foot`. You may add classes and elements; do not rename or remove these.
11. Put CSS and JS for a new feature in `EXTRA_CSS` / `EXTRA_JS` in `shelfkit/site.py`. Do not edit
    `shelfkit/theme.py` unless the issue asks to change the base look.
12. When you change a file, keep everything in it that the issue does not ask you to change, including
    existing tests. Never delete a test to make the suite pass.
13. Keep f-strings simple: build joins, loops and conditionals in a variable first, then put only
    the variable inside the f-string. Avoid backslashes in Python source where you can.
