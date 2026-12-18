# factory-sandbox

A tiny practice repo (a bookshop library and its shop page, Shelf & Co.) for the [software factory](https://factory.129-225-78-215.sslip.io) demo.
Agents (planner, coder, tester, reviewer) pick up issues here and open pull requests with proof.

Nothing here is real. Pull requests are made by AI agents and are never merged into anything that matters.

Run the tests: `python -m pytest -q`

See the shop page: `python -c "from shelfkit.catalog import sample_inventory; from shelfkit.site import render_page; print(render_page(sample_inventory()))" > shop.html`
