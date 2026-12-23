"""The shop's web page: Shelf & Co., rendered from an Inventory as one HTML string.

The page must work with no network: inline CSS and JS only, no external fonts, images or scripts.
Markup hooks other code and tests rely on (keep them):
  <header class="top">            shop name, search box (#search) and cart button (#cart-btn)
  <main class="grid">             one <article class="book"> per book, in render order
  <article class="book" data-isbn data-author data-price data-stock>
      .cover  .title  .byline  .price  .stock  button.add
  <footer class="foot">           the page footer
"""
from html import escape

from shelfkit.inventory import Inventory
from shelfkit.models import Book
from shelfkit.theme import BASE_CSS, BASE_JS

SHOP_NAME = "Shelf & Co."

# Styles and scripts for new features go here (the base look lives in shelfkit/theme.py).
EXTRA_CSS = """
.modal{position:fixed;inset:0;background:rgba(0,0,0,.7);display:none;align-items:center;justify-content:center;z-index:10;padding:22px}
.modal.open{display:flex}
.modal-content{background:#15141c;border:1px solid #2c2a37;border-radius:14px;padding:22px;width:min(440px,100%);position:relative;display:flex;flex-direction:column;gap:12px}
.modal-content .close{position:absolute;top:12px;right:14px;background:none;border:0;color:#a6a3b5;font-size:20px;cursor:pointer}
.modal-content .isbn{color:#7d7a8c;font-size:13px}
"""
EXTRA_JS = """
const modal=document.createElement('div');modal.className='modal';
modal.innerHTML='<div class="modal-content"><button class="close">&times;</button><div class="cover"></div><div class="title"></div><div class="byline"></div><div class="isbn"></div><div class="stock"></div><div class="row"><span class="price"></span><button class="add">Add to cart</button></div></div>';
document.body.appendChild(modal);
const mClose=modal.querySelector('.close'),mCover=modal.querySelector('.cover'),mTitle=modal.querySelector('.title'),mByline=modal.querySelector('.byline'),mIsbn=modal.querySelector('.isbn'),mStock=modal.querySelector('.stock'),mPrice=modal.querySelector('.price'),mAdd=modal.querySelector('.add');
mClose.addEventListener('click',()=>modal.classList.remove('open'));
modal.addEventListener('click',e=>{if(e.target===modal)modal.classList.remove('open');});
books.forEach(b=>{
  b.addEventListener('click',e=>{
    if(e.target.closest('button'))return;
    mCover.style.background=b.querySelector('.cover').style.background;
    mCover.textContent=b.querySelector('.cover').textContent;
    mTitle.textContent=b.querySelector('.title').textContent;
    mByline.textContent=b.querySelector('.byline').textContent;
    mIsbn.textContent='ISBN: '+b.dataset.isbn;
    mStock.textContent=b.querySelector('.stock').textContent;
    mPrice.textContent=b.querySelector('.price').textContent;
    const stock=parseInt(b.dataset.stock,10);
    if(stock===0){mAdd.disabled=true;mAdd.textContent='Unavailable';}else{mAdd.disabled=false;mAdd.textContent='Add to cart';}
    mAdd.onclick=()=>{
      if(stock>0){
        cart.push({title:mTitle.textContent,price:+b.dataset.price});
        draw();
        box.classList.add('open');
      }
    };
    modal.classList.add('open');
  });
});
"""


def money(cents: int) -> str:
    """Cents as a euro amount for the page, e.g. 1250 -> '€12.50'."""
    return f"€{cents // 100}.{cents % 100:02d}"


def cover_colors(isbn: str) -> tuple[str, str]:
    """Two colours for a book's cover, stable for the same ISBN."""
    h = sum(ord(c) * (i + 1) for i, c in enumerate(isbn)) % 360
    return f"hsl({h} 45% 34%)", f"hsl({(h + 40) % 360} 55% 18%)"


def render_card(book: Book) -> str:
    """One book as an <article class="book"> card."""
    a, b = cover_colors(book.isbn)
    sold_out = book.stock == 0
    button = ('<button class="add" disabled>Unavailable</button>'
              if sold_out
              else '<button class="add">Add to cart</button>')
    return (
        f'<article class="book" data-isbn="{escape(book.isbn)}" data-author="{escape(book.author)}" '
        f'data-price="{book.price}" data-stock="{book.stock}">'
        f'<div class="cover" style="background:linear-gradient(150deg,{a},{b})">{escape(book.title)}</div>'
        f'<div class="info"><div class="title">{escape(book.title)}</div>'
        f'<div class="byline">{escape(book.author)}</div>'
        f'<div class="stock">{book.stock} in stock</div>'
        f'<div class="row"><span class="price">{money(book.price)}</span>{button}</div></div>'
        "</article>"
    )


def render_page(inventory: Inventory, shop_name: str = SHOP_NAME) -> str:
    """The whole shop page as an HTML document."""
    books = inventory.books()
    cards = "".join(render_card(b) for b in books) or '<p class="empty">No books yet.</p>'
    name = escape(shop_name)
    logo = name.replace("&amp;", "<b>&amp;</b>")
    head = (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{name}</title><style>{BASE_CSS}{EXTRA_CSS}</style></head><body>'
    )
    top = (
        f'<header class="top"><div class="logo">{logo}</div>'
        '<input id="search" type="search" placeholder="Search books or authors" aria-label="Search">'
        '<button id="cart-btn" type="button">Cart<span>0</span></button></header>'
        '<div class="cart" id="cart"><ul></ul><div class="total"></div></div>'
    )
    hero = (
        '<section class="hero"><h1>Books worth staying in for.</h1>'
        '<p>An independent shop, picked by people who read.</p></section>'
    )
    grid = f'<main class="grid">{cards}</main>'
    foot = f'<footer class="foot">{name} · a demo shop for the software factory</footer>'
    script = f'<script>{BASE_JS}{EXTRA_JS}</script>'
    return head + top + hero + grid + foot + script + '</body></html>'
