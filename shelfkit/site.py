"""The shop's web page: Shelf & Co., rendered from an Inventory as one HTML string.

The page must work with no network: inline CSS and JS only, no external fonts, images or scripts.
Markup hooks other code and tests rely on (keep them):
  <header class="top">            shop name, search box (#search) and cart button (#cart-btn)
  <main class="grid">             one <article class="book"> per book, in render order
  <article class="book" data-isbn data-author data-price data-stock>
      .cover  .title  .author  .price  .stock  button.add
  <footer class="foot">           the page footer
"""
from html import escape
from collections import Counter

from shelfkit.inventory import Inventory
from shelfkit.models import Book

SHOP_NAME = "Shelf & Co."

CSS = """
*{box-sizing:border-box}html,body{margin:0;background:#0b0a0f;color:#ecebf2;font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.top{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:14px 22px;background:rgba(11,10,15,.86);backdrop-filter:blur(8px);border-bottom:1px solid #24222e}
.logo{font:600 19px Georgia,serif;letter-spacing:-.01em;white-space:nowrap}.logo b{color:#f5b971}
#search{flex:1;min-width:0;max-width:420px;margin-left:auto;background:#15141c;border:1px solid #2c2a37;border-radius:999px;color:inherit;padding:9px 16px;font:inherit}
#search:focus{outline:none;border-color:#f5b971}
#cart-btn{border:1px solid #2c2a37;background:#15141c;color:inherit;border-radius:999px;padding:8px 14px;font:inherit;cursor:pointer;white-space:nowrap}
#cart-btn span{display:inline-block;min-width:20px;margin-left:6px;border-radius:999px;background:#f5b971;color:#1b1406;font-weight:700;font-size:12px;text-align:center}
.hero{padding:28px 22px 6px}.hero h1{margin:0;font:600 clamp(24px,4vw,34px)/1.15 Georgia,serif}.hero p{margin:6px 0 0;color:#a6a3b5}
.authors{display:flex;gap:8px;overflow-x:auto;padding:14px 22px 0;scrollbar-width:none}
.authors::-webkit-scrollbar{display:none}
.author{border:1px solid #2c2a37;background:#15141c;color:#a6a3b5;border-radius:999px;padding:6px 14px;font:inherit;font-size:13.5px;cursor:pointer;white-space:nowrap}
.author.active{background:#f5b971;color:#1b1406;border-color:#f5b971;font-weight:600}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:18px;padding:18px 22px 28px}
[hidden]{display:none!important}
.book{display:flex;flex-direction:column;background:#13121a;border:1px solid #24222e;border-radius:14px;overflow:hidden;position:relative}
.cover{aspect-ratio:4/3;display:flex;align-items:flex-end;padding:14px;font:600 17px/1.2 Georgia,serif;color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.4)}
.info{padding:12px 14px 14px;display:flex;flex-direction:column;gap:2px;flex:1}
.title{font-weight:600;line-height:1.3}.book .author{color:#a6a3b5;font-size:13.5px}
.row{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto;padding-top:10px}
.price{font-weight:700;color:#f5b971}.stock{color:#7d7a8c;font-size:12.5px}
.add{border:0;border-radius:999px;background:#f5b971;color:#1b1406;font-weight:700;padding:6px 12px;cursor:pointer;font:inherit;font-size:13px}
.add:disabled{background:#2c2a37;color:#7d7a8c;cursor:not-allowed}
.cart{position:fixed;right:16px;top:64px;width:min(320px,calc(100vw - 32px));background:#15141c;border:1px solid #2c2a37;border-radius:14px;padding:14px;display:none;box-shadow:0 20px 50px rgba(0,0,0,.5)}
.cart.open{display:block}.cart ul{list-style:none;margin:0 0 8px;padding:0}.cart li{display:flex;justify-content:space-between;gap:10px;padding:4px 0;border-bottom:1px solid #24222e}
.foot{padding:22px;border-top:1px solid #24222e;color:#7d7a8c;font-size:13px;text-align:center}
.empty{grid-column:1/-1;color:#7d7a8c;text-align:center;padding:30px}
@media (max-width:520px){.top{flex-wrap:wrap}#cart-btn{margin-left:auto}#search{order:3;max-width:none;flex-basis:100%}.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:14px}.hero{padding:20px 14px 0}.authors{padding:10px 14px 0}}
"""

JS = """
const q=document.getElementById('search'),books=[...document.querySelectorAll('.book')],cart=[];
let currentAuthor='';
function filterBooks(){
  const t=q.value.trim().toLowerCase();
  books.forEach(b=>{
    const matchAuthor=!currentAuthor||b.dataset.author===currentAuthor;
    const matchSearch=!t||b.textContent.toLowerCase().includes(t);
    b.hidden=!(matchAuthor&&matchSearch);
  });
}
q.addEventListener('input',filterBooks);
document.querySelectorAll('.authors .author').forEach(btn=>{
  btn.addEventListener('click',()=>{
    document.querySelectorAll('.authors .author').forEach(el=>el.classList.remove('active'));
    btn.classList.add('active');
    currentAuthor=btn.dataset.author;
    filterBooks();
  });
});
const box=document.getElementById('cart'),btn=document.getElementById('cart-btn');
btn.addEventListener('click',()=>box.classList.toggle('open'));
function money(c){return '\u20ac'+(c/100).toFixed(2)}
function draw(){btn.querySelector('span').textContent=cart.length;
 box.querySelector('ul').innerHTML=cart.length?cart.map(b=>'<li><span>'+b.title+'</span><span>'+money(b.price)+'</span></li>').join(''):'<li>Your cart is empty</li>';
 box.querySelector('.total').textContent='Total '+money(cart.reduce((s,b)=>s+b.price,0))}
books.forEach(b=>{const a=b.querySelector('.add');if(a)a.addEventListener('click',()=>{cart.push({title:b.querySelector('.title').textContent,price:+b.dataset.price});draw();box.classList.add('open')})});
draw();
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
              if sold_out else '<button class="add">Add to cart</button>')
    return (
        f'<article class="book" data-isbn="{escape(book.isbn)}" data-author="{escape(book.author)}" '
        f'data-price="{book.price}" data-stock="{book.stock}">'
        f'<div class="cover" style="background:linear-gradient(150deg,{a},{b})">{escape(book.title)}</div>'
        f'<div class="info"><div class="title">{escape(book.title)}</div>'
        f'<div class="author">{escape(book.author)}</div>'
        f'<div class="stock">{book.stock} in stock</div>'
        f'<div class="row"><span class="price">{money(book.price)}</span>{button}</div></div>'
        "</article>"
    )


def render_page(inventory: Inventory, shop_name: str = SHOP_NAME) -> str:
    """The whole shop page as an HTML document."""
    books = inventory.books()
    cards = "".join(render_card(b) for b in books) or '<p class="empty">No books yet.</p>'
    name = escape(shop_name)

    author_counts = Counter(b.author for b in books)
    sorted_authors = sorted(author_counts.keys())

    authors_html = ['<nav class="authors">']
    authors_html.append('<button class="author active" data-author="">All</button>')
    for author in sorted_authors:
        count = author_counts[author]
        esc_author = escape(author)
        authors_html.append(f'<button class="author" data-author="{esc_author}">{esc_author} ({count})</button>')
    authors_html.append('</nav>')
    authors_nav = "".join(authors_html)

    return (
        "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
        f'<title>{name}</title><style>{CSS}</style></head><body>'
        f'<header class="top"><div class="logo">{name.replace("&amp;", "<b>&amp;</b>")}</div>'
        '<input id="search" type="search" placeholder="Search books or authors" aria-label="Search">'
        '<button id="cart-btn" type="button">Cart<span>0</span></button></header>'
        '<div class="cart" id="cart"><ul></ul><div class="total"></div></div>'
        '<section class="hero"><h1>Books worth staying in for.</h1>'
        "<p>An independent shop, picked by people who read.</p></section>"
        f'{authors_nav}'
        f'<main class="grid">{cards}</main>'
        f'<footer class="foot">{name} · a demo shop for the software factory</footer>'
        f"<script>{JS}</script></body></html>"
    )
