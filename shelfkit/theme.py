"""The shop's base look: the page CSS and the search/cart script, inlined by site.render_page.

Leave this file alone unless an issue asks to change the base look. Put styles and scripts for a new
feature in EXTRA_CSS and EXTRA_JS in shelfkit/site.py: they are added after these.
"""

BASE_CSS = """
*{box-sizing:border-box}html,body{margin:0;background:#0b0a0f;color:#ecebf2;font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.top{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:14px 22px;background:rgba(11,10,15,.86);backdrop-filter:blur(8px);border-bottom:1px solid #24222e}
.logo{font:600 19px Georgia,serif;letter-spacing:-.01em;white-space:nowrap}.logo b{color:#f5b971}
#search{flex:1;min-width:0;max-width:420px;margin-left:auto;background:#15141c;border:1px solid #2c2a37;border-radius:999px;color:inherit;padding:9px 16px;font:inherit}
#search:focus{outline:none;border-color:#f5b971}
#cart-btn{border:1px solid #2c2a37;background:#15141c;color:inherit;border-radius:999px;padding:8px 14px;font:inherit;cursor:pointer;white-space:nowrap}
#cart-btn span{display:inline-block;min-width:20px;margin-left:6px;border-radius:999px;background:#f5b971;color:#1b1406;font-weight:700;font-size:12px;text-align:center}
.hero{padding:28px 22px 6px}.hero h1{margin:0;font:600 clamp(24px,4vw,34px)/1.15 Georgia,serif}.hero p{margin:6px 0 0;color:#a6a3b5}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:18px;padding:18px 22px 28px}
[hidden]{display:none!important}
.book{display:flex;flex-direction:column;background:#13121a;border:1px solid #24222e;border-radius:14px;overflow:hidden;position:relative}
.cover{aspect-ratio:4/3;display:flex;align-items:flex-end;padding:14px;font:600 17px/1.2 Georgia,serif;color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.4)}
.info{padding:12px 14px 14px;display:flex;flex-direction:column;gap:2px;flex:1}
.title{font-weight:600;line-height:1.3}.byline{color:#a6a3b5;font-size:13.5px}
.row{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto;padding-top:10px}
.price{font-weight:700;color:#f5b971}.stock{color:#7d7a8c;font-size:12.5px}
.add{border:0;border-radius:999px;background:#f5b971;color:#1b1406;font-weight:700;padding:6px 12px;cursor:pointer;font:inherit;font-size:13px;font-weight:700}
.add:disabled{background:#2c2a37;color:#7d7a8c;cursor:not-allowed}
.cart{position:fixed;right:16px;top:64px;width:min(320px,calc(100vw - 32px));background:#15141c;border:1px solid #2c2a37;border-radius:14px;padding:14px;display:none;box-shadow:0 20px 50px rgba(0,0,0,.5)}
.cart.open{display:block}.cart ul{list-style:none;margin:0 0 8px;padding:0}.cart li{display:flex;justify-content:space-between;gap:10px;padding:4px 0;border-bottom:1px solid #24222e}
.foot{padding:22px;border-top:1px solid #24222e;color:#7d7a8c;font-size:13px;text-align:center}
.empty{grid-column:1/-1;color:#7d7a8c;text-align:center;padding:30px}
@media (max-width:520px){.top{flex-wrap:wrap}#cart-btn{margin-left:auto}#search{order:3;max-width:none;flex-basis:100%}.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:14px}.hero{padding:20px 14px 0}}
"""

BASE_JS = """
const q=document.getElementById('search'),books=[...document.querySelectorAll('.book')],cart=[];
q.addEventListener('input',()=>{const t=q.value.trim().toLowerCase();books.forEach(b=>{b.hidden=!!t&&!b.textContent.toLowerCase().includes(t)})});
const box=document.getElementById('cart'),btn=document.getElementById('cart-btn');
btn.addEventListener('click',()=>box.classList.toggle('open'));
function money(c){return '\\u20ac'+(c/100).toFixed(2)}
function draw(){btn.querySelector('span').textContent=cart.length;
 box.querySelector('ul').innerHTML=cart.length?cart.map(b=>'<li><span>'+b.title+'</span><span>'+money(b.price)+'</span></li>').join(''):'<li>Your cart is empty</li>';
 box.querySelector('.total').textContent='Total '+money(cart.reduce((s,b)=>s+b.price,0))}
books.forEach(b=>{const a=b.querySelector('.add');if(a)a.addEventListener('click',()=>{cart.push({title:b.querySelector('.title').textContent,price:+b.dataset.price});draw();box.classList.add('open')})});
draw();
"""
