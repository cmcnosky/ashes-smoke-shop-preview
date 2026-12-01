"""Customer-facing accessory demo. Inventory provenance stays in the background."""
from pathlib import Path
import html, json, re
from urllib.parse import quote
R=Path(__file__).resolve().parent
def e(value): return html.escape(str(value),quote=True)
def slug(value): return re.sub(r'[^a-z0-9]+','-',value.lower()).strip('-')
def inventory(): return json.loads((R/'inventory.json').read_text())['products']
CATEGORIES={'glass':'Glass & pipes','grinders':'Grinders','papers':'Papers & cones','trays':'Rolling trays','lighters':'Lighters','storage':'Storage','cleaning':'Cleaning & care','scents':'Scents & incense'}
def price(p):
 amounts=[o['amount_minor'] for o in p['options']]
 return ('From ' if min(amounts)!=max(amounts) else '')+f'${min(amounts)/100:,.2f}'
def card(p):
 return f'''<article class="retail-card" data-product-purchase data-retail-item data-id="{e(p['id'])}" data-name="{e(p['name'])}" data-brand="{e(p['brand'])}" data-category="{e(p['category'])}" data-price="{min(o['amount_minor'] for o in p['options'])}" data-search="{e(p['name']+' '+p['brand']+' '+CATEGORIES[p['category']]+' '+p['description'])}"><a class="retail-product-image" data-retail-product-link href="product-{p['id']}.html" aria-label="View {e(p['name'])}"><img src="{p['image']}" alt="{e(p['name'])}" width="500" height="500" loading="lazy"></a><div class="retail-card-body"><a class="retail-brand" href="explore.html?brand={e(quote(p['brand']))}#shop-products">{e(p['brand'])}</a><h2><a data-retail-product-link href="product-{p['id']}.html">{e(p['name'])}</a></h2><div class="retail-card-bottom"><p class="retail-price" data-product-price="{p['id']}">{price(p)}</p><button class="add-to-cart" type="button" data-cart-add="{p['id']}" aria-label="{'Choose options for' if len(p['options'])>1 else 'Add'} {e(p['name'])}{'' if len(p['options'])>1 else ' to cart'}">{'Choose options' if len(p['options'])>1 else 'Add to cart'}</button></div></div></article>'''
def collection(products,title='Good gear. Local spirit.',intro='Glass, papers, grinders and the little things that make the setup yours.'):
 counts={k:sum(p['category']==k for p in products) for k in CATEGORIES}
 brands=sorted({p['brand'] for p in products},key=str.casefold)
 return f'''<section class="retail-hero"><div><span class="retail-kicker">ASHES SMOKE SHOP / DENTON + LEWISVILLE</span><h1>{e(title)}</h1><p>{e(intro)}</p></div><a class="retail-shop-stamp" href="locations.html"><span aria-hidden="true">✦</span><b>Two local shops.</b><span>Find your Ashes ↗</span></a></section><section class="retail-shop" id="shop-products" aria-label="Shop accessories"><div class="retail-toolbar"><label class="retail-search"><span class="visually-hidden">Search products</span><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><circle cx="10" cy="10" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="m15 15 6 6" stroke="currentColor" stroke-width="2"/></svg><input type="search" name="q" data-retail-search placeholder="Search glass, RAW, grinders…" autocomplete="off" aria-controls="product-grid"></label><button class="retail-filter-toggle" type="button" aria-expanded="false" aria-controls="shop-filters"><span data-retail-filter-label>Filters</span></button><label class="retail-sort"><span>Sort</span><select name="sort" data-retail-sort><option value="featured">Featured</option><option value="price-low">Price: low to high</option><option value="price-high">Price: high to low</option><option value="name">Name: A–Z</option></select></label></div><nav class="retail-chips" aria-label="Shop by category"><button type="button" data-retail-category="all" aria-pressed="true">All accessories</button>{''.join(f'<button type="button" data-retail-category="{k}" aria-pressed="false">{v}</button>' for k,v in CATEGORIES.items() if counts[k])}</nav><div class="retail-applied" data-retail-applied hidden aria-label="Active filters"><span>Showing</span><div data-retail-applied-items></div><button type="button" data-retail-reset>Clear all</button></div><div class="retail-layout"><aside class="retail-sidebar" id="shop-filters"><div class="retail-filter-heading"><h2>Filters</h2><button type="button" data-retail-reset>Reset</button></div><label>Category<select name="category" data-retail-category-select><option value="all">All accessories</option>{''.join(f'<option value="{k}">{v} ({counts[k]})</option>' for k,v in CATEGORIES.items() if counts[k])}</select></label><label>Brand<select name="brand" data-retail-brand><option value="all">All brands</option>{''.join(f'<option value="{e(b)}">{e(b)}</option>' for b in brands)}</select></label><label>Price<select name="price" data-retail-price><option value="all">Any price</option><option value="under-10">Under $10</option><option value="10-25">$10–$24.99</option><option value="25-50">$25–$49.99</option><option value="over-50">$50 and up</option></select></label><div class="retail-sidebar-note"><b>A proper shop, a practice order.</b><p>Browse accessories from nearby retailers. Call Ashes to confirm current in-store availability.</p><a href="catalog-about.html">Catalog and checkout details ↗</a></div></aside><div class="retail-main"><div class="retail-results"><p data-retail-count role="status" aria-live="polite">{len(products)} products</p><span>Reference prices · Store availability unconfirmed</span></div><div class="retail-grid" id="product-grid">{''.join(card(p) for p in products)}</div><div class="retail-empty" hidden><h2>No matches this time.</h2><p>Try another search or clear your filters.</p><button class="button dark" type="button" data-retail-reset>Show all products</button></div></div></div></section>'''
def home_page(store_sections, stores):
    products = inventory()
    products_by_id = {p['id']: p for p in products}
    departments = [
        ('glass', 'sm-48748-ooze-steamboat-silicone-bubbler'),
        ('grinders', 'mj-arsenal-4-piece-grinder'),
        ('papers', 'blazy-susan-color-combo-cones-1-25-50ct'),
        ('trays', 'raw-large-rolling-tray'),
        ('lighters', 'zippo-lighter-gambling-design'),
        ('storage', 'raw-smell-proof-cozy-jar-6oz'),
        ('cleaning', 'formula-420-original-glass-pipe-cleaner-12oz'),
        ('scents', 'smoke-odor-candle-havana-nights'),
    ]
    tiles = []
    for category, product_id in departments:
        example = products_by_id[product_id]
        count = sum(p['category'] == category for p in products)
        label = 'item' if count == 1 else 'items'
        tiles.append(f"""
            <a class="department" aria-label="Shop {e(CATEGORIES[category])}, {count} {label}" href="explore.html?category={category}#shop-products">
              <span class="department-name">{e(CATEGORIES[category])}</span>
              <span class="department-count">{count} {label} <span aria-hidden="true">→</span></span>
              <img src="{e(example['image'])}" alt="{e(example['name'])}" loading="lazy" width="124" height="124">
            </a>""")
    quick_locations = ''.join(
        f'<a href="{s["id"]}.html"><strong>{e(s["name"])}</strong><span>{e(s["hours"])} daily</span><small>{e(s["street"].split(",")[0])}</small><i aria-hidden="true">↗</i></a>'
        for s in stores
    )
    featured = ''.join(card(products_by_id[key]) for key in (
        'raw-large-rolling-tray', 'mj-arsenal-4-piece-grinder',
        'blazy-susan-color-combo-cones-1-25-50ct', 'sm-48748-ooze-steamboat-silicone-bubbler',
    ))
    return f"""
    <section class="front-cover" aria-labelledby="cover-title">
      <div class="cover-copy">
        <p class="cover-local">Denton &amp; Old Town Lewisville</p>
        <h1 id="cover-title">A smoke shop<br>with a little<br><em>more soul.</em></h1>
        <p class="cover-intro">Glass, papers, grinders and everyday essentials. Find your setup or stop by either shop.</p>
        <div class="cover-actions">
          <a class="button" href="explore.html">Shop accessories <span aria-hidden="true">→</span></a>
          <a class="cover-guide" href="categories.html">In-store guide</a>
        </div>
      </div>
      <figure class="cover-art"><img src="assets/ashes-v4-hero.webp" srcset="assets/ashes-cover-700.webp 700w, assets/ashes-v4-hero.webp 1254w" sizes="(max-width: 640px) 100vw, 54vw" alt="Ashes skeleton behind a counter of glass, papers and grinders" width="1254" height="1254" fetchpriority="high"></figure>
    </section>
    <nav class="visit-strip" aria-label="Store hours and locations">
      <span class="visit-label">Visit the shops</span>{quick_locations}
    </nav>
    <section class="home-shop-section" aria-labelledby="home-category-heading">
      <div class="department-heading">
        <h2 id="home-category-heading">Shop by category</h2>
        <form action="explore.html#shop-products" method="get" class="department-search" role="search" aria-label="Accessory catalog">
          <label class="visually-hidden" for="home-query">Search accessories by product or brand</label>
          <input id="home-query" name="q" type="search" placeholder="Product or brand" maxlength="120">
          <button type="submit">Search</button>
        </form>
      </div>
      <div class="departments">{''.join(tiles)}</div>
    </section>
    <section class="home-featured" aria-labelledby="home-featured-heading">
      <div class="home-section-heading"><div><h2 id="home-featured-heading">On the accessory shelf</h2>
        <p>Featured accessories · Retailer reference prices</p></div>
        <a class="text-link" href="explore.html">Shop all {len(products)} accessories →</a></div>
      <div class="retail-grid">{featured}</div>
    </section>
    <section class="home-visit" id="locations" aria-labelledby="home-visit-heading">
      <div class="home-section-heading"><h2 id="home-visit-heading">Find your shop</h2>
      <a class="text-link" href="locations.html">Locations &amp; hours →</a></div>{store_sections}
    </section>
    <aside class="local-history"><img src="assets/craft-p225.webp" width="1800" height="1200" loading="lazy" alt="A glass artist working at a torch during a Denton event in 2018">
      <div><p>Denton · April 20, 2018</p><h2>A night at the glass torch</h2>
      <a href="archive.html">Explore the photo archive <span aria-hidden="true">→</span></a></div>
    </aside>
    """

def build_catalog(page,icon):
 products=inventory()
 # Only generated catalog pages are retired; source research and Git history remain.
 for pattern in ('product-*.html','brand-*.html'):
  for old in (R/'docs').glob(pattern): old.unlink()
 body=collection(products)
 for name in ('explore.html','merchandise.html'):
  page(name,'Shop Glass, Papers & Accessories','Browse smoke-shop accessories, search the catalog, and build a cart.',body,'products')
 for p in products:
  other=[x for x in products if x['category']==p['category'] and x['id']!=p['id']][:4]
  option_control=f'<div data-product-options="{p["id"]}"></div>' if len(p['options'])>1 else f'<p class="retail-option">{e(p["options"][0]["label"])}</p>'
  source=p['source']
  details=f'''<nav class="retail-breadcrumb" aria-label="Breadcrumb"><a href="explore.html#shop-products" data-retail-return>← Back to products</a><span aria-hidden="true">/</span><a href="explore.html?category={p['category']}#shop-products">{CATEGORIES[p['category']]}</a></nav><section class="retail-detail"><div class="retail-detail-photo"><img data-detail-image="{p['id']}" src="{p['options'][0].get('image',p['image'])}" alt="{e(p['name'])}" width="700" height="700" fetchpriority="high"></div><div class="retail-detail-copy" data-product-purchase><a class="retail-brand" href="explore.html?brand={e(quote(p['brand']))}#shop-products">{e(p['brand'])}</a><h1>{e(p['name'])}</h1><p class="retail-price" data-product-price="{p['id']}">{price(p)}</p><p class="retail-reference">Retailer reference price · Store availability unconfirmed</p><p class="retail-description">{e(p['description'])}</p>{option_control}<button class="add-to-cart" data-cart-add="{p['id']}" type="button">Add to cart</button><p class="retail-detail-note">Try checkout with pickup or shipping. No payment or real order.</p><details class="retail-source-note"><summary>Product details & source</summary><p>This product and its photo are included as a storefront example based on <a href="{e(source['url'])}" target="_blank" rel="noopener">{e(source['retailer'])}’s listing ↗</a>, checked {e(source['checked_at'][:10])}. The price and options shown are that retailer’s published reference, not Ashes’s confirmed stock or pricing.</p><p>{e(p.get('source_note','Online availability can change. The source listing is not proof of a completed purchase.'))}</p></details></div></section>'''
  if other:details+='<section class="retail-related"><h2>Keep building your setup</h2><div class="retail-grid">'+''.join(card(x) for x in other)+'</div></section>'
  page('product-'+p['id']+'.html',p['name'],p['description'],details,'products')
 brands=sorted({p['brand'] for p in products},key=str.casefold)
 brandbody='<section class="retail-hero"><div><span class="retail-kicker">FIND YOUR FAVORITES</span><h1>Shop by brand.</h1><p>Names you know. Accessories worth a closer look.</p></div></section><section class="retail-brands">'+''.join(f'<a href="explore.html?brand={e(quote(b))}#shop-products"><h2>{e(b)}</h2><span>{sum(p["brand"]==b for p in products)} {"product" if sum(p["brand"]==b for p in products)==1 else "products"} <b>↗</b></span></a>' for b in brands)+'</section>'
 page('brands.html','Accessory Brands','Browse accessory brands in the product guide.',brandbody,'brands')
 for name,title,root in [('cart.html','Your cart','cart'),('checkout.html','Checkout','checkout')]:
  page(name,title,'Review your selections. Test checkout does not charge a payment or place an order.',f'<section class="store-page-heading mint"><a class="text-link" href="explore.html">← Keep shopping</a><h1>{title}</h1></section><section class="cart-shell"><div data-{root}-root></div><noscript>Enable JavaScript to use the shopping cart and test checkout.</noscript></section>','products')
 rows=''.join(f'<tr><td><a href="product-{p["id"]}.html">{e(p["name"])}</a></td><td>{e(p["source"]["retailer"])}</td><td>{price(p)}</td><td><a href="{e(p["source"]["url"])}" target="_blank" rel="noopener">Listing ↗</a></td></tr>' for p in products)
 about=f'''<section class="retail-hero"><div><span class="retail-kicker">CATALOG & CHECKOUT</span><h1>How the catalog works</h1><p>Browse accessory examples and compare reference prices. No real transactions take place here.</p></div></section><section class="retail-about"><h2>Where the products come from</h2><p>The {len(products)} products in this catalog are sourced from public listings by nearby smoke shops. Product names, photos and reference prices are shown for product and price reference. They do not establish Ashes’s current inventory, prices, supplier relationships or availability.</p><h2>How the catalog and practice checkout work</h2><p>Search, category and brand filters, price sorting, product pages, a saved cart, quantity changes, pickup and shipping choices, example tax and shipping calculations, and a confirmation saved in this browser. The checkout does not collect payment details, send an order, reserve stock or contact Ashes. Contact and address fields are not stored by this site. Cart selections remain in this browser.</p><h2>Before taking real orders</h2><p>Ashes would supply its approved product records, stock, prices, policies and fulfillment settings, and connect its own payment and order systems. Competitor photos would need permission for continued use or replacement with Ashes-owned or licensed images before a production launch. The example $5 shipping fee and 8.25% tax are examples for showing calculations, not quotes or tax determinations.</p><details><summary>View product references · checked November 12, 2026</summary><div class="retail-source-table"><table><thead><tr><th>Product</th><th>Retailer</th><th>Reference price</th><th>Source</th></tr></thead><tbody>{rows}</tbody></table></div></details></section>'''
 page('catalog-about.html','About the Catalog and Checkout','Product sources and how practice checkout works.',about,'products')
