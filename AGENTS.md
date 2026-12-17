# Rules for agents working in this repo

This file is the repo's context for the software factory. Every agent reads it first.

## What this is
`shelfkit` is a tiny Python library for a small bookshop: books, stock, prices and text helpers.
Pure Python 3.12, standard library only. No network, no files, no new dependencies.

## Layout
- `shelfkit/models.py`: the `Book` dataclass
- `shelfkit/inventory.py`: the `Inventory` class (stock by ISBN)
- `shelfkit/pricing.py`: prices in whole cents (int), discounts
- `shelfkit/text.py`: small text helpers
- `tests/`: pytest tests, one file per module

## Rules
1. Change only files under `shelfkit/` and `tests/`. Never touch this file, CI or packaging.
2. Money is always an `int` number of cents. Never use floats for money in return values.
3. Every new public function or method gets a docstring and at least two tests.
4. Bad input raises `ValueError` with a short, plain message. Never return `None` for an error.
5. Keep functions small and typed (type hints on every argument and return).
6. Do not change the behaviour of existing functions unless the issue asks for it.
7. Tests must pass with `python -m pytest -q`.
