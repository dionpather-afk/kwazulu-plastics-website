# Shop pages for the KwaZulu Plastics builder. Loaded by build.py (shares its helpers: page, e, I, BIZ, wa_link, ...).

def money(r):
    return 'R' + f'{r:,.0f}'.replace(',', ' ') if r is not None else 'Price on request'

def from_price(p):
    ps = [v['price'] for v in p['variants'] if v['price'] is not None]
    return min(ps) if ps else None

def img(p):
    return f"assets/img/p/{p['slug']}.webp"

DEMO_NOTE = ('<span class="demo-tag" title="Indicative price from South African retail listings (Dec 2026). KwaZulu Plastics confirms the final price.">indicative</span>'
             if DEMO_PRICES else '')
CAT_NAME = {c[0]: c[1] for c in CATEGORIES}


def card(p):
    fp = from_price(p)
    multi = len(p['variants']) > 1
    price = (('from ' if multi else '') + money(fp)) if fp is not None else 'Price on request'
    if multi or fp is None:
        btn = f'<a class="btn btn-outline btn-sm" href="{p["slug"]}.html">{"Choose size" if fp is not None else "Ask us"}</a>'
    else:
        btn = f'<button type="button" class="btn btn-primary btn-sm" data-add-sku="{e(p["variants"][0]["sku"])}">{I["cart"]} Add</button>'
    skus = ' '.join(v['sku'].lower() + ' ' + v['label'].lower() for v in p['variants'])
    sizes_n = len(p['variants'])
    return (f'<article class="pcard reveal" data-cat="{p["cat"]}" data-name="{e(p["name"].lower())}" data-skus="{e(skus)}" data-price="{fp or 0}">'
            f'<a class="pcard-img" href="{p["slug"]}.html"><img src="{img(p)}" alt="{e(p["name"])}" width="800" height="600" loading="lazy">'
            f'<span class="pcard-cat">{e(CAT_NAME[p["cat"]])}</span></a>'
            f'<div class="pcard-body"><h3><a href="{p["slug"]}.html">{e(p["name"])}</a></h3>'
            f'<p class="pcard-unit">{e(p["unit"])} · {sizes_n} size{"s" if sizes_n > 1 else ""}</p>'
            f'<div class="pcard-foot"><span class="price">{price} {DEMO_NOTE if fp is not None else ""}</span>{btn}</div></div></article>')


def products():
    chips = '<button type="button" class="chip" aria-pressed="true" data-filter="all">All products</button>' + ''.join(
        f'<button type="button" class="chip" aria-pressed="false" data-filter="{c[0]}">{e(c[1])}</button>' for c in CATEGORIES)
    grid = ''.join(card(p) for p in PRODUCTS)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "KwaZulu Plastics shop",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/{p['slug']}.html", "name": p['name']}
                              for i, p in enumerate(PRODUCTS)]}
    body = page_hero('Shop', 'Shop pipes, fittings &amp; more',
                     'Order online for collection in Umbilo or delivery. Pay securely by card or Instant EFT with PayFast.') + f'''
<section class="alt shop"><div class="wrap">
 <div class="shop-bar">
  <label class="search"><span class="sr">Search products or part numbers</span>{I['search']}<input type="search" data-shop-search placeholder="Search name, size or part number (e.g. 110 mm, KZP-PVC)"></label>
  <select data-shop-sort aria-label="Sort products"><option value="">Sort: featured</option><option value="low">Price: low to high</option><option value="high">Price: high to low</option><option value="az">Name A–Z</option></select>
 </div>
 <div class="chips-row" role="group" aria-label="Filter by range">{chips}</div>
 <p class="shop-count" data-shop-count aria-live="polite">{len(PRODUCTS)} products</p>
 <div class="pgrid" data-shop-grid>{grid}</div>
 <div class="empty-state" data-shop-empty hidden><h3>No match</h3><p>We may still stock it. <a href="quote.html">Ask us for a quote</a> or WhatsApp us a photo.</p></div>
 <div class="custom-card reveal"><div class="icon">{I['tools']}</div><div><h3>Need something made?</h3><p>We fabricate custom items from PVC.</p></div><a class="btn btn-outline" href="fabrication.html">Custom fabrication</a></div>
</div></section>'''
    return page('products.html', 'Shop | PVC, HDPE & LDPE Pipes and Fittings Online | KwaZulu Plastics',
                'Buy PVC pipes and fittings, valves, HDPE and LDPE pipe, compression fittings, rainwater goods, drainage, borehole casings and copper online from KwaZulu Plastics, Durban. Collect or delivery.',
                body, [crumbs_ld('Shop', 'products.html'), ld])


def product_page(p):
    multi = len(p['variants']) > 1
    fp = from_price(p)
    can_buy = fp is not None
    sizes = ''.join(
        f'<label class="size"><input type="radio" name="size" value="{e(v["sku"])}"{" checked" if i == 0 else ""}>'
        f'<span><b>{e(v["label"])}</b><small>{money(v["price"])}</small></span></label>'
        for i, v in enumerate(p['variants']))
    specs = ''.join(f'<tr><th scope="row">{e(k)}</th><td>{e(val)}</td></tr>' for k, val in p['specs'])
    skus = ''.join(f'<tr><td>{e(v["label"])}</td><td><code>{e(v["sku"])}</code></td><td>{money(v["price"])}</td></tr>' for v in p['variants'])
    rel = [x for x in PRODUCTS if x['cat'] == p['cat'] and x['slug'] != p['slug']][:4]
    ask = f'quote.html?item={e(p["name"].replace(" ", "+"))}'
    if can_buy:
        buy = (f'<div class="qty-row"><div class="qty" data-qty><button type="button" data-step="-1" aria-label="Less">−</button>'
               f'<input type="number" min="1" max="999" value="1" aria-label="Quantity" data-qty-input>'
               f'<button type="button" data-step="1" aria-label="More">+</button></div>'
               f'<button type="button" class="btn btn-primary btn-lg" data-add-selected>{I["cart"]} Add to cart</button></div>'
               f'<button type="button" class="btn btn-navy btn-block" data-buy-now>Buy now</button>')
    else:
        buy = f'<a class="btn btn-primary btn-lg" href="{ask}">Ask for sizes &amp; price</a>'
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p['name'], "description": p['desc'],
          "image": f"{DOMAIN}/{img(p)}", "brand": {"@type": "Brand", "name": "KwaZulu Plastics"}, "category": CAT_NAME[p['cat']],
          "sku": p['variants'][0]['sku']}
    if LIVE and not DEMO_PRICES and can_buy:
        ld["offers"] = {"@type": "AggregateOffer", "priceCurrency": "ZAR", "lowPrice": fp,
                        "highPrice": max(v['price'] for v in p['variants'] if v['price'] is not None), "offerCount": len(p['variants'])}
    placeholder = ' <span class="demo-tag">placeholder</span>' if PLACEHOLDER_SKUS else ''
    related = ''
    if rel:
        related = f'<h2 class="rel-h">More in {e(CAT_NAME[p["cat"]])}</h2><div class="pgrid rel">' + ''.join(card(x) for x in rel) + '</div>'
    body = f'''<section class="product"><div class="wrap">
 <p class="crumbs dark"><a href="index.html">Home</a> / <a href="products.html">Shop</a> / <a href="products.html?cat={p['cat']}">{e(CAT_NAME[p['cat']])}</a> / {e(p['name'])}</p>
 <div class="pgrid-2">
  <div class="pmedia">
   <div class="stage" data-stage data-part="{e(json.dumps(p['render']))}"><img src="{img(p)}" alt="{e(p['name'])}" width="800" height="600" data-stage-img>
    <button type="button" class="spin-btn" data-spin3d>{I['cube']} Spin in 3D</button></div>
   <p class="fine">3D illustration, not a photo. Colour and finish may vary.</p>
  </div>
  <div class="pinfo" data-product="{e(p['slug'])}">
   <p class="eyebrow">{e(CAT_NAME[p['cat']])}</p>
   <h1>{e(p['name'])}</h1>
   <p class="lead-dark">{e(p['desc'])}</p>
   <div class="price-big"><span data-price>{money(p['variants'][0]['price'])}</span> {DEMO_NOTE if can_buy else ''}<small>{e(p['unit'])}</small></div>
   <p class="sku-line">Part no. <code data-sku>{e(p['variants'][0]['sku'])}</code>{placeholder}</p>
   <fieldset class="sizes"><legend>{'Choose size' if multi else 'Size'}</legend><div class="size-grid">{sizes}</div></fieldset>
   {buy}
   <ul class="perks"><li>{I['store']} Collect free from Umbilo, Durban</li><li>{I['truck']} Delivery in Durban &amp; KZN, nationwide on quote</li><li>{I['shield']} Secure payment with PayFast</li></ul>
   <a class="wa-inline" href="{wa_link('Hi KwaZulu Plastics, I have a question about ' + p['name'] + '.')}" target="_blank" rel="noopener">{I['wa']} Ask about this product on WhatsApp</a>
  </div>
 </div>
 <div class="ptabs">
  <div class="card"><h2>Specifications</h2><table class="spec">{specs}</table><p class="fine">Need a spec sheet or certificate? <a href="{ask}+spec+sheet">Ask us</a>.</p></div>
  <div class="card"><h2>Sizes &amp; part numbers</h2><table class="spec skus"><thead><tr><th>Size</th><th>Part no.</th><th>Price</th></tr></thead><tbody>{skus}</tbody></table></div>
 </div>
 {related}
</div></section>'''
    return page(p['slug'] + '.html', f"{p['name']} | KwaZulu Plastics, Durban",
                f"{p['name']}: {p['desc']} Order online from KwaZulu Plastics in Umbilo, Durban.",
                body, [crumbs_ld('Shop', 'products.html'), ld],
                extra_js=f'<script type="module" src="assets/js/viewer3d.js?v={ASSET_V}"></script>')


def checkout():
    def fee_label(d):
        return 'Free' if d['fee'] == 0 else ('Quoted' if d['fee'] is None else money(d['fee']))
    opts = ''.join(
        f'<label class="ship-opt"><input type="radio" name="ship" value="{d["id"]}"{" checked" if i == 0 else ""}>'
        f'<span><b>{e(d["name"])}</b><small>{e(d["note"])}</small></span><em>{fee_label(d)}</em></label>'
        for i, d in enumerate(DELIVERY))
    demo = 'Prices are indicative South African market prices for this preview; KwaZulu Plastics confirms final prices. ' if DEMO_PRICES else ''
    body = page_hero('Checkout', 'Checkout', 'Three quick steps. Our sales team confirms stock before anything is dispatched.') + f'''
<section class="alt"><div class="wrap">
 <form class="co" data-checkout novalidate>
  <ol class="steps" data-steps><li class="on">Details</li><li>Delivery</li><li>Payment</li></ol>
  <div class="co-grid">
   <div class="co-main">
    <fieldset class="card" data-panel="1"><legend class="h3">1. Your details</legend>
     <div class="form">
      <div class="row"><div><label for="c-name">Full name <span class="req">*</span></label><input id="c-name" name="name" autocomplete="name" maxlength="80" required><p class="field-error">Please enter your name.</p></div>
      <div><label for="c-company">Company</label><input id="c-company" name="company" autocomplete="organization" maxlength="80"></div></div>
      <div class="row"><div><label for="c-phone">Mobile <span class="req">*</span></label><input id="c-phone" name="phone" type="tel" autocomplete="tel" placeholder="082 123 4567" required><p class="field-error">Please enter a valid mobile number.</p></div>
      <div><label for="c-email">Email <span class="req">*</span></label><input id="c-email" name="email" type="email" autocomplete="email" required><p class="field-error">Please enter a valid email (for your receipt).</p></div></div>
      <div><label for="c-vat">VAT number (for a tax invoice)</label><input id="c-vat" name="vat" maxlength="20" inputmode="numeric"></div>
     </div>
     <button type="button" class="btn btn-primary" data-next="2">Continue to delivery</button>
    </fieldset>
    <fieldset class="card" data-panel="2" hidden><legend class="h3">2. Collection or delivery</legend>
     <div class="ship-opts">{opts}</div>
     <div class="form" data-address hidden>
      <div><label for="c-street">Street address <span class="req">*</span></label><input id="c-street" name="street" autocomplete="address-line1" maxlength="160"><p class="field-error">Please enter the delivery address.</p></div>
      <div class="row"><div><label for="c-suburb">Suburb</label><input id="c-suburb" name="suburb" autocomplete="address-line2" maxlength="80"></div>
      <div><label for="c-city">Town / city <span class="req">*</span></label><input id="c-city" name="city" autocomplete="address-level2" maxlength="80"><p class="field-error">Please enter the town or city.</p></div></div>
      <div class="row"><div><label for="c-postal">Postal code</label><input id="c-postal" name="postal" inputmode="numeric" maxlength="4" autocomplete="postal-code"></div>
      <div><label for="c-notes">Delivery notes</label><input id="c-notes" name="notes" maxlength="200" placeholder="Gate code, site contact, best time"></div></div>
     </div>
     <div class="btn-row"><button type="button" class="btn btn-outline" data-next="1">Back</button><button type="button" class="btn btn-primary" data-next="3">Continue to payment</button></div>
    </fieldset>
    <fieldset class="card" data-panel="3" hidden><legend class="h3">3. Payment</legend>
     <div class="pay-opts">
      <label class="pay-opt"><input type="radio" name="pay" value="payfast" checked><span><b>{I['shield']} Card or Instant EFT (PayFast)</b><small>You pay on PayFast's own secure page. We never see your card details.</small></span></label>
      <label class="pay-opt"><input type="radio" name="pay" value="eft"><span><b>Bank transfer (EFT)</b><small>We send our banking details with your order number. Your order is held for 3 working days.</small></span></label>
      <label class="pay-opt"><input type="radio" name="pay" value="whatsapp"><span><b>{I['wa']} Send my order on WhatsApp</b><small>Our sales team confirms stock and price with you, then you pay.</small></span></label>
     </div>
     <p class="note" data-quote-note hidden>You chose delivery outside KZN, so we first confirm the delivery cost with you. You pay after that.</p>
     <label class="agree"><input type="checkbox" name="agree" data-agree> I accept the <a href="terms.html" target="_blank">terms of sale</a> and the <a href="delivery-returns.html" target="_blank">delivery &amp; returns policy</a>.</label>
     <p class="field-error" data-agree-err>Please accept the terms to continue.</p>
     <div class="btn-row"><button type="button" class="btn btn-outline" data-next="2">Back</button><button type="submit" class="btn btn-primary btn-lg" data-place>Place order</button></div>
    </fieldset>
   </div>
   <aside class="co-sum card" aria-label="Order summary"><h2 class="h3">Order summary</h2><div data-sum-lines></div><div data-sum-totals></div>
    <p class="fine">{demo}Stock is confirmed before dispatch.</p></aside>
  </div>
 </form>
 <div class="empty-state" data-co-empty hidden><h3>Your cart is empty</h3><p><a class="btn btn-primary" href="products.html">Go to the shop</a></p></div>
</div></section>
<div class="modal-bg" data-modal hidden><div class="modal" role="dialog" aria-modal="true" aria-labelledby="pf-t"><h2 id="pf-t">Preview mode</h2>
 <p>On the live website, this step takes you to <b>PayFast's secure payment page</b> to pay by card or Instant EFT, then brings you straight back to your order confirmation.</p>
 <p class="fine">No payment is taken in this preview.</p>
 <div class="btn-row"><button type="button" class="btn btn-outline" data-modal-close>Back</button><button type="button" class="btn btn-primary" data-modal-ok>Simulate a successful payment</button></div></div></div>'''
    return page('checkout.html', 'Checkout | KwaZulu Plastics', 'Secure checkout for KwaZulu Plastics online orders.', body)


def complete():
    body = page_hero('Order', 'Thank you!', 'Your order has been received.') + f'''
<section class="alt"><div class="wrap"><div class="card done" data-done hidden>
 <p class="eyebrow">Order number</p><h2 class="order-ref" data-ref>—</h2>
 <p class="status-pill" data-status>Received</p>
 <div data-done-lines></div><div data-done-totals></div>
 <h3>What happens next</h3>
 <ol class="next" data-next-steps></ol>
 <div class="btn-row"><a class="btn btn-wa" data-done-wa href="#" target="_blank" rel="noopener">{I['wa']} WhatsApp us about this order</a><a class="btn btn-outline" href="products.html">Keep shopping</a></div>
</div><div class="empty-state" data-done-empty hidden><h3>No recent order found</h3><p><a href="products.html">Go to the shop</a></p></div></div></section>'''
    return page('order-complete.html', 'Order received | KwaZulu Plastics', 'Your KwaZulu Plastics order.', body)


def legal(slug, title, h1, sections):
    note = ('<p class="draft-note"><b>Draft for KwaZulu Plastics to review.</b> TLC drafted this page from standard South African '
            'online-shop terms. KwaZulu Plastics must confirm it before the live shop opens.</p>')
    inner = ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{x}</p>' for x in ps) for h, ps in sections)
    body = page_hero(title, h1, '') + f'<section><div class="wrap prose">{note}{inner}</div></section>'
    return page(slug, f'{title} | KwaZulu Plastics', f'{title} for online orders from KwaZulu Plastics, Durban.', body)


def terms():
    return legal('terms.html', 'Terms of sale', 'Terms of sale', [
        ('Who we are', [f"KwaZulu Plastics, {BIZ['street']}, {BIZ['suburb']}, Durban {BIZ['code']}. Tel {BIZ['tel']}. Email {BIZ['email_info']}."]),
        ('Orders', ['Your order is an offer to buy. We confirm stock and price before we dispatch. If an item is out of stock we contact you to offer an alternative, a later date or a refund for that item.']),
        ('Prices', ['Prices are in South African Rand. Delivery is added at checkout. The price confirmed on your order is the price you pay.']),
        ('Payment', ['You can pay by card or Instant EFT through PayFast, or by bank transfer. We never see or store your card details. Orders paid by bank transfer are held for 3 working days.']),
        ('Delivery and collection', ['See our <a href="delivery-returns.html">delivery &amp; returns policy</a>.']),
        ('Cancelling', ['Under the Electronic Communications and Transactions Act you may cancel an online order within 7 days of receiving the goods, without giving a reason. You pay the cost of returning the goods. Goods cut, fabricated or ordered specially for you cannot be cancelled once work has started.']),
        ('Your consumer rights', ['Nothing in these terms limits your rights under the Consumer Protection Act.']),
    ])


def delivery_returns():
    def fee(d):
        return 'free' if d['fee'] == 0 else ('cost confirmed before you pay' if d['fee'] is None else money(d['fee']))
    rows = ''.join(f"<li><b>{e(d['name'])}</b>: {fee(d)}. {e(d['note'])}</li>" for d in DELIVERY)
    free = f' Free Durban delivery on orders over {money(FREE_DELIVERY_OVER)}.' if FREE_DELIVERY_OVER else ''
    return legal('delivery-returns.html', 'Delivery & returns', 'Delivery &amp; returns', [
        ('Collection and delivery', [f'<ul>{rows}</ul>{free}']),
        ('Checking your order', ['Please check your goods when you collect them or when they are delivered, and tell us about any damage or missing items within 2 working days.']),
        ('Returns', ['You may return unused goods in their original condition within 7 days of delivery (Electronic Communications and Transactions Act). Contact us first so we can arrange it. Cut lengths, fabricated and special-order items cannot be returned unless they are faulty.']),
        ('Faulty goods', ['If something is faulty, contact us within 6 months. We will repair, replace or refund it, as the Consumer Protection Act requires.']),
        ('Refunds', ['Refunds are paid to the card or bank account you paid from, within 10 working days of us receiving the returned goods.']),
    ])


PAGES_EXTRA = {'checkout.html': checkout, 'order-complete.html': complete, 'terms.html': terms, 'delivery-returns.html': delivery_returns}


def products_json():
    out = {'demo': DEMO_PRICES, 'placeholderSku': PLACEHOLDER_SKUS, 'wa': BIZ['wa'], 'email': BIZ['email_sales'],
           'freeOver': FREE_DELIVERY_OVER, 'delivery': DELIVERY, 'items': {}}
    for p in PRODUCTS:
        for v in p['variants']:
            if v['price'] is None:
                continue
            out['items'][v['sku']] = {'slug': p['slug'], 'name': p['name'], 'size': v['label'], 'price': v['price'],
                                      'unit': p['unit'], 'img': img(p)}
    return out
