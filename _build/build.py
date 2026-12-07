#!/usr/bin/env python3
"""KwaZulu Plastics website — page builder (TLC, Route B code-first).

python3 _build/build.py          -> preview build into repo root (noindex, for GitHub Pages)
python3 _build/build.py --live   -> live build into _dist/ (indexable, sitemap, .htaccess)

All business content lives in this file. Edit here, rebuild, commit.
"""
import json, os, shutil, sys, html
from datetime import date

LIVE = '--live' in sys.argv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_dist') if LIVE else ROOT
ASSET_V = '110'               # bump on every release (cache-busting)
DOMAIN = 'https://kwazuluplastics.co.za'
TODAY = date.today().isoformat()

BIZ = {
    'name': 'KwaZulu Plastics',
    'street': '81 Sphiwe Zuma Avenue', 'suburb': 'Umbilo', 'city': 'Durban', 'code': '4075',
    'tel': '031 306 5226', 'tel_link': '+27313065226',
    'fax': '086 236 2676',
    'email_sales': 'sales@kwazuluplastics.co.za',
    'email_accounts': 'accounts@kwazuluplastics.co.za',
    'email_info': 'info@kwazuluplastics.co.za',
    'wa': '27836600466', 'wa_display': '083 660 0466',
    'facebook': 'https://www.facebook.com/pages/Kwazulu-Plastics/1599988486940246',
}
PEOPLE = [
    ('Jay', 'Sales', [('083 660 0466', '+27836600466')]),
    ('Ronnie', 'Sales', [('083 291 8990', '+27832918990'), ('083 604 4476', '+27836044476')]),
    ('Jenna', 'Accounts', [('060 469 2817', '+27604692817')]),
]
MAP_SRC = 'https://maps.google.com/maps?q=81+Sphiwe+Zuma+Avenue,+Umbilo,+Durban,+4075&output=embed'
MAP_LINK = 'https://www.google.com/maps/search/?api=1&query=81+Sphiwe+Zuma+Avenue+Umbilo+Durban+4075'

# ---------------------------------------------------------------- icons
def ic(path, fill=False):
    if fill:
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{path}</svg>'
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'

I = {
 'phone': ic('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'),
 'wa': ic('<path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.1 4.9 4.3 2.4 1 2.9.8 3.4.7.5-.1 1.7-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm0-21.6A11.8 11.8 0 0 0 1.9 17.9L.2 24l6.3-1.6A11.8 11.8 0 1 0 12 .2z"/>', True),
 'mail': ic('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
 'pin': ic('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>'),
 'fax': ic('<path d="M6 9V2h12v7"/><rect x="2" y="9" width="20" height="9" rx="2"/><path d="M6 14h12v8H6z"/>'),
 'fb': ic('<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v7h4v-7h3l1-4h-4V8a0 0 0 0 1 0 0z"/>'),
 'pipe': ic('<rect x="2" y="8" width="20" height="8" rx="1"/><path d="M6 8v8M18 8v8"/>'),
 'elbow': ic('<path d="M4 4h6v6a4 4 0 0 0 4 4h6v6h-6A10 10 0 0 1 4 10z"/>'),
 'valve': ic('<path d="M2 14h6M16 14h6M8 10h8v8H8z"/><path d="M12 10V5M8 5h8"/>'),
 'gutter': ic('<path d="M3 5h18l-2 4H5z"/><path d="M14 9v9a2 2 0 0 0 2 2h4"/>'),
 'drain': ic('<path d="M2 12h20"/><path d="M5 12v.01M9 12v.01M13 12v.01M17 12v.01"/><path d="M2 8h20v8H2z"/>'),
 'borehole': ic('<path d="M9 2h6v20H9z"/><path d="M9 14h6M9 17h6M9 20h6"/><path d="M4 8h16"/>'),
 'copper': ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/>'),
 'tools': ic('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>'),
 'building': ic('<path d="M3 21h18M5 21V7l7-4 7 4v14"/><path d="M9 21v-6h6v6M9 10h.01M15 10h.01"/>'),
 'road': ic('<path d="M4 22 8 2M20 22 16 2M12 4v3M12 11v3M12 18v3"/>'),
 'flask': ic('<path d="M9 2h6M10 2v6L4 19a2 2 0 0 0 2 3h12a2 2 0 0 0 2-3L14 8V2"/><path d="M7 15h10"/>'),
 'snow': ic('<path d="M12 2v20M4.9 4.9l14.2 14.2M2 12h20M4.9 19.1 19.1 4.9"/>'),
 'leaf': ic('<path d="M11 20A7 7 0 0 1 4 13c0-6 6-10 16-10 0 10-4 16-9 17z"/><path d="M4 21c3-6 7-9 12-12"/>'),
 'family': ic('<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2 21v-2a5 5 0 0 1 10 0v2M13 21v-1.5a4 4 0 0 1 8 0V21"/>'),
 'globe': ic('<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>'),
 'award': ic('<circle cx="12" cy="9" r="6"/><path d="M8.5 14 7 22l5-3 5 3-1.5-8"/>'),
 'arrow': ic('<path d="M5 12h14M13 6l6 6-6 6"/>'),
}

# ---------------------------------------------------------------- catalogue
# Product names come from the client's current website (home + products pages).
CATS = [
 ('pvc', 'PVC pipes & fittings', 'pipe', 'PVC pipe and fittings for plumbing above and below ground.', [
   ('PVC pipes', 'PVC pipe for plumbing, building and civil work.'),
   ('PVC solvent cement fittings', 'Bends, junctions, sockets and adaptors that join with solvent cement.'),
   ('PVC valves', 'PVC valves for controlling flow in plastic pipe systems.'),
   ('BSP threaded fittings', 'Threaded fittings with British Standard Pipe (BSP) threads.'),
   ('SV piping', 'Soil and vent (SV) piping for building drainage.'),
   ('PVC welding rods', 'Welding rods for joining and repairing PVC.'),
 ]),
 ('poly', 'HDPE, LDPE & compression', 'elbow', 'Polyethylene pipe systems and the fittings that go with them.', [
   ('HDPE pipes & fittings', 'High-density polyethylene pipe and fittings.'),
   ('LDPE pipes & fittings', 'Low-density polyethylene pipe and fittings.'),
   ('Compression fittings', 'Push-together compression fittings for poly pipe.'),
   ('Compression saddles', 'Saddles for branching off an existing pipe.'),
   ('Nylon fittings', 'Nylon fittings for poly pipe connections.'),
   ('Cascade clamps', 'Clamps for securing pipe connections.'),
 ]),
 ('drainage', 'Drainage, civil & ducting', 'drain', 'Underground and civil-works pipe, drainage and cable ducting.', [
   ('Underground piping', 'Pipe and fittings for below-ground installation.'),
   ('Underground stormwater pipe & fittings', 'For carrying stormwater away underground.'),
   ('Slotted sub-soil drainage pipe', 'Slotted pipe that drains water out of the soil.'),
   ('Cable ducting', 'Ducting that protects underground cables.'),
   ('Long-radius cable bends', 'Long-radius bends from 50mm to 160mm.'),
 ]),
 ('rainwater', 'Rainwater goods', 'gutter', 'Everything that carries rainwater off the roof and away from the building.', [
   ('Down pipes', 'Down pipes that carry roof water to the ground.'),
   ('Rainwater heads', 'Heads that collect water at the top of a down pipe.'),
   ('Offsets', 'Offsets that move a down pipe around walls and ledges.'),
   ('Shoes', 'Shoes that direct water out at the foot of a down pipe.'),
   ('Spreaders', 'Spreaders that spread water onto a lower roof.'),
 ]),
 ('water', 'Boreholes, tanks & copper', 'borehole', 'Borehole materials, water storage and copper plumbing.', [
   ('Borehole casings', 'Casings that line and protect a borehole.'),
   ('Borehole screens', 'Screens that let water into the borehole and keep sand out.'),
   ('Plastic tanks', 'Plastic tanks — ask us for available sizes.'),
   ('Copper pipes & fittings', 'Copper pipe and fittings for plumbing.'),
 ]),
]

INDUSTRIES = [('building', 'Building'), ('road', 'Civil construction'), ('flask', 'Chemical'),
              ('snow', 'Air-conditioning'), ('leaf', 'Agricultural')]

FAQ = [
 ('Where is KwaZulu Plastics?', f"We are at {BIZ['street']}, {BIZ['suburb']}, {BIZ['city']}, {BIZ['code']}."),
 ('What does KwaZulu Plastics sell?', 'Plastic pipework, valves, tanks and fittings: PVC plumbing fittings, HDPE and LDPE pipe and fittings, rainwater goods, sub-soil and stormwater drainage, borehole casings and screens, cable ducting, and copper pipes and fittings.'),
 ('Do you make custom PVC items?', 'Yes. We fabricate custom items from PVC. Send us a sketch or measurements and we will quote.'),
 ('Which industries do you supply?', 'We supply the building, civil construction, chemical, air-conditioning and agricultural industries.'),
 ('Are your products local or imported?', 'We sell both locally made and imported products.'),
 ('How do I get a price?', f"Use the quote form on this website, WhatsApp us on {BIZ['wa_display']}, call {BIZ['tel']} or email {BIZ['email_sales']}."),
 ('How long has KwaZulu Plastics been trading?', 'KwaZulu Plastics was founded in 2002. Our founder, Mr Jay Shamprasadh, has more than 40 years of experience in the plastics industry.'),
]

NAV = [('index.html', 'Home'), ('about.html', 'About'), ('products.html', 'Products'),
       ('fabrication.html', 'Fabrication'), ('faq.html', 'FAQ'), ('contact.html', 'Contact')]
ALL_ITEMS = [n for c in CATS for n, _ in c[4]] + ['Custom PVC fabrication']

# ---------------------------------------------------------------- layout
def e(s): return html.escape(s, quote=True)

def wa_link(text):
    from urllib.parse import quote
    return f"https://wa.me/{BIZ['wa']}?text={quote(text)}"

def ld_business():
    return {
      "@context": "https://schema.org", "@type": "Store", "name": BIZ['name'],
      "description": "Family-run plastics supplier and fabricator in Durban: PVC, HDPE and LDPE pipes and fittings, valves, tanks, rainwater goods, drainage, borehole casings and cable ducting.",
      "url": DOMAIN + '/', "telephone": BIZ['tel_link'], "email": BIZ['email_info'],
      "foundingDate": "2002", "founder": {"@type": "Person", "name": "Jay Shamprasadh"},
      "image": DOMAIN + '/assets/img/og-image.png', "logo": DOMAIN + '/assets/img/kzp-logo-navy.png',
      "address": {"@type": "PostalAddress", "streetAddress": BIZ['street'], "addressLocality": BIZ['suburb'] + ', ' + BIZ['city'],
                  "addressRegion": "KwaZulu-Natal", "postalCode": BIZ['code'], "addressCountry": "ZA"},
      "areaServed": "KwaZulu-Natal", "sameAs": [BIZ['facebook']],
    }

def page(slug, title, desc, body, ld=None, hero_preload=False):
    url = DOMAIN + '/' + ('' if slug == 'index.html' else slug)
    robots = 'index,follow' if LIVE else 'noindex,nofollow'
    navlinks = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == slug else ""}>{n}</a></li>' for h, n in NAV)
    navlinks += f'<li><a href="quote.html"{" aria-current=\"page\"" if slug == "quote.html" else ""}>Quote</a></li>'
    navlinks += f'<li><a class="btn" href="order.html"{" aria-current=\"page\"" if slug == "order.html" else ""}>Order now <span class="order-count" data-order-count hidden>0</span></a></li>'
    lds = [ld_business()] + (ld or [])
    ld_html = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    csp = ("default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; font-src 'self'; script-src 'self'; "
           "frame-src https://maps.google.com https://www.google.com; connect-src 'self'; base-uri 'self'; form-action 'none'; object-src 'none'")
    return f'''<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#002e68">
<meta property="og:type" content="website">
<meta property="og:site_name" content="KwaZulu Plastics">
<meta property="og:locale" content="en_ZA">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/inter-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css?v={ASSET_V}">
{ld_html}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
 <span class="hide-sm">{e(BIZ['street'])}, {e(BIZ['suburb'])}, Durban</span>
 <a href="tel:{BIZ['tel_link']}">Tel {BIZ['tel']}</a>
 <a href="mailto:{BIZ['email_sales']}" class="hide-sm">{BIZ['email_sales']}</a>
</div></div>
<header class="site-header">
 <nav class="wrap nav" aria-label="Main">
  <a class="brand" href="index.html" aria-label="KwaZulu Plastics home"><picture><source type="image/webp" srcset="assets/img/kzp-logo-navy.webp"><img src="assets/img/kzp-logo-navy.png" alt="KwaZulu Plastics" width="752" height="105"></picture></a>
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links"><span></span></button>
  <ul class="nav-links" id="nav-links">{navlinks}</ul>
 </nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
 <div class="wrap">
  <div class="cols">
   <div>
    <a class="brand" href="index.html" aria-label="KwaZulu Plastics home"><picture><source type="image/webp" srcset="assets/img/kzp-logo-white.webp"><img src="assets/img/kzp-logo-white.png" alt="KwaZulu Plastics" width="752" height="105" loading="lazy"></picture></a>
    <p>Family-run plastics supplier and fabricator in Durban since 2002. Pipes, fittings, valves, tanks and custom PVC work.</p>
   </div>
   <div><h4>Pages</h4><ul>{''.join(f'<li><a href="{h}">{n}</a></li>' for h, n in NAV)}<li><a href="order.html">Order now</a></li><li><a href="quote.html">Get a Quote</a></li></ul></div>
   <div><h4>Products</h4><ul>{''.join(f'<li><a href="products.html#{c[0]}">{c[1]}</a></li>' for c in CATS)}<li><a href="fabrication.html">Custom PVC fabrication</a></li></ul></div>
   <div><h4>Contact</h4><ul>
    <li>{e(BIZ['street'])}<br>{e(BIZ['suburb'])}, Durban, {BIZ['code']}</li>
    <li><a href="tel:{BIZ['tel_link']}">Tel {BIZ['tel']}</a></li>
    <li><a href="{wa_link('Hi KwaZulu Plastics, I have an enquiry.')}" target="_blank" rel="noopener">WhatsApp {BIZ['wa_display']}</a></li>
    <li><a href="mailto:{BIZ['email_sales']}">{BIZ['email_sales']}</a></li>
    <li><a href="{BIZ['facebook']}" target="_blank" rel="noopener">Facebook</a></li>
   </ul></div>
  </div>
  <div class="legal"><span>&copy; <span id="year">{date.today().year}</span> KwaZulu Plastics. All rights reserved.</span><span><a href="privacy.html">Privacy policy</a> · Website by <a href="https://talentlearnconsult.com" target="_blank" rel="noopener">Talent Learn Consult</a></span></div>
 </div>
</footer>
<a class="wa-float" href="{wa_link('Hi KwaZulu Plastics, I would like to place an order.')}" target="_blank" rel="noopener" aria-label="Order or chat with KwaZulu Plastics on WhatsApp">{I['wa']}<span class="wa-label">Order on WhatsApp</span></a>
<div class="toast" role="status" aria-live="polite" hidden></div>
<script src="assets/js/main.js?v={ASSET_V}" defer></script>
</body>
</html>
'''

def page_hero(crumb, h1, lead):
    return f'''<section class="page-hero"><div class="wrap">
 <p class="crumbs"><a href="index.html">Home</a> / {e(crumb)}</p>
 <h1>{h1}</h1>
 <p class="lead">{lead}</p>
</div></section>'''

def crumbs_ld(name, slug):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + '/'},
        {"@type": "ListItem", "position": 2, "name": name, "item": DOMAIN + '/' + slug}]}

CTA = f'''<section><div class="wrap"><div class="cta reveal">
 <div><h2>Need pipes, fittings or a custom part?</h2><p>Send us your list and we'll come back to you with a price. WhatsApp is quickest.</p></div>
 <div class="btn-row"><a class="btn btn-wa" href="{wa_link('Hi KwaZulu Plastics, I would like a quote.')}" target="_blank" rel="noopener">{I['wa']} WhatsApp us</a><a class="btn btn-ghost" href="order.html">Order form</a></div>
</div></div></section>'''

HERO_ART = '''<svg viewBox="0 0 520 420" role="img" aria-label="Illustration of PVC pipes and fittings">
 <defs>
  <linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#e3eaf3"/><stop offset="1" stop-color="#b9c6d6"/></linearGradient>
  <linearGradient id="pb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fb6f0"/><stop offset=".5" stop-color="#1689d8"/><stop offset="1" stop-color="#0b5a99"/></linearGradient>
  <linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b97a8"/><stop offset=".5" stop-color="#5d6b7e"/><stop offset="1" stop-color="#394657"/></linearGradient>
  <linearGradient id="pbv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0b5a99"/><stop offset=".5" stop-color="#1689d8"/><stop offset="1" stop-color="#5fb6f0"/></linearGradient>
 </defs>
 <!-- back grey pipe -->
 <rect x="40" y="60" width="380" height="54" rx="4" fill="url(#pg)"/>
 <ellipse cx="420" cy="87" rx="14" ry="27" fill="#2c3846"/><ellipse cx="420" cy="87" rx="9" ry="20" fill="#1b232d"/>
 <ellipse cx="40" cy="87" rx="14" ry="27" fill="#6f7d90"/>
 <!-- blue pipe with elbow going down -->
 <path d="M20 150h300a70 70 0 0 1 70 70v150h-62V220a8 8 0 0 0-8-8H20z" fill="url(#pb)"/>
 <path d="M328 212a8 8 0 0 1 8 8v150h-8z" fill="#0b4f86" opacity=".4"/>
 <rect x="318" y="150" width="20" height="62" fill="#0f78c2"/>
 <rect x="322" y="300" width="74" height="22" rx="4" fill="#0e6db0"/>
 <ellipse cx="359" cy="372" rx="31" ry="12" fill="#0a4c80"/><ellipse cx="359" cy="372" rx="22" ry="8" fill="#062f52"/>
 <ellipse cx="20" cy="181" rx="12" ry="31" fill="#5fb6f0"/>
 <!-- white pipe with tee -->
 <rect x="60" y="250" width="230" height="56" rx="4" fill="url(#pw)"/>
 <rect x="140" y="236" width="76" height="84" rx="6" fill="url(#pw)" stroke="#c6d2e0"/>
 <rect x="150" y="320" width="56" height="70" fill="url(#pw)"/>
 <ellipse cx="178" cy="390" rx="28" ry="10" fill="#9fb0c4"/><ellipse cx="178" cy="390" rx="19" ry="6" fill="#71839a"/>
 <ellipse cx="290" cy="278" rx="12" ry="28" fill="#a9b8ca"/><ellipse cx="290" cy="278" rx="8" ry="20" fill="#7d8ea4"/>
 <ellipse cx="60" cy="278" rx="12" ry="28" fill="#f3f6fa"/>
 <!-- valve -->
 <rect x="420" y="190" width="70" height="40" rx="6" fill="#e5484d"/>
 <rect x="447" y="160" width="16" height="32" fill="#c0392b"/>
 <rect x="425" y="150" width="60" height="14" rx="7" fill="#e5484d"/>
 <rect x="400" y="196" width="22" height="28" rx="3" fill="url(#pbv)"/><rect x="488" y="196" width="22" height="28" rx="3" fill="url(#pbv)"/>
 <!-- highlights -->
 <rect x="40" y="66" width="380" height="6" rx="3" fill="#fff" opacity=".25"/>
 <rect x="20" y="156" width="300" height="7" rx="3" fill="#fff" opacity=".35"/>
 <rect x="60" y="256" width="230" height="7" rx="3" fill="#fff" opacity=".9"/>
</svg>'''

# ---------------------------------------------------------------- pages
def home():
    cats = ''.join(f'''<a class="card hover reveal" href="products.html#{cid}"><div class="icon">{I[icon]}</div><h3>{e(name)}</h3><p>{e(blurb)}</p><span class="more">View range →</span></a>'''
                   for cid, name, icon, blurb, _ in CATS)
    cats += f'''<a class="card hover reveal" href="fabrication.html"><div class="icon">{I['tools']}</div><h3>Custom PVC fabrication</h3><p>Made-to-order items fabricated from PVC to your measurements.</p><span class="more">Find out more →</span></a>'''
    inds = ''.join(f'<li>{I[i]}{n}</li>' for i, n in INDUSTRIES)
    body = f'''<section class="hero"><div class="wrap">
 <div>
  <p class="eyebrow">Durban · Since 2002</p>
  <h1>Plastic pipes, fittings &amp; valves — from people who know them</h1>
  <p class="lead">A family-run supplier and fabricator in Umbilo, Durban. Locally made and imported products for building, civil, chemical, air-conditioning and agricultural work.</p>
  <ul class="hero-badges"><li>40+ years' experience</li><li>Local &amp; imported stock</li><li>Custom PVC fabrication</li></ul>
  <div class="btn-row">
   <a class="btn btn-primary" href="order.html">Place an order {I['arrow']}</a>
   <a class="btn btn-ghost" href="products.html">See our products</a>
  </div>
 </div>
 <div class="hero-art">{HERO_ART}</div>
</div></section>

<div class="strip"><div class="wrap">
 <a href="tel:{BIZ['tel_link']}"><span class="ic">{I['phone']}</span><div><b>Call</b><span>{BIZ['tel']}</span></div></a>
 <a href="{wa_link('Hi KwaZulu Plastics, I have an enquiry.')}" target="_blank" rel="noopener"><span class="ic">{I['wa']}</span><div><b>WhatsApp</b><span>{BIZ['wa_display']}</span></div></a>
 <a href="mailto:{BIZ['email_sales']}"><span class="ic">{I['mail']}</span><div><b>Email</b><span>Sales team</span></div></a>
 <a href="{MAP_LINK}" target="_blank" rel="noopener"><span class="ic">{I['pin']}</span><div><b>Visit</b><span>Umbilo, Durban</span></div></a>
</div></div>

<section><div class="wrap">
 <div class="section-head"><p class="eyebrow">What we supply</p><h2>Our product range</h2><p>From a single fitting to a full site order. Choose a range to see what's in it, then ask us for a price.</p></div>
 <div class="grid g3">{cats}</div>
</div></section>

<section class="alt"><div class="wrap split">
 <div class="reveal">
  <p class="eyebrow">Who we are</p>
  <h2>A family business that gives you personal service</h2>
  <p>KwaZulu Plastics was founded in 2002 by Mr Jay Shamprasadh, who has more than 40 years of experience in the plastics industry. Being family run, we give our customers a personal level of service that you might not find elsewhere.</p>
  <ul class="ticks">
   <li>Plastic pipework, valves, tanks and fittings</li>
   <li>Locally made and imported products</li>
   <li>Custom items fabricated from PVC</li>
  </ul>
  <a class="btn btn-outline" href="about.html">About us</a>
 </div>
 <div class="stats reveal">
  <div class="stat"><b>2002</b><span>Founded in Durban</span></div>
  <div class="stat"><b>40+</b><span>Years of industry experience</span></div>
  <div class="stat"><b>5</b><span>Industries supplied</span></div>
  <div class="stat"><b>Local</b><span>&amp; imported products</span></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="section-head center"><p class="eyebrow">Industries</p><h2>Who we supply</h2></div>
 <ul class="chips reveal">{inds}</ul>
</div></section>
{CTA}'''
    return page('index.html', 'KwaZulu Plastics | PVC Pipes, Fittings & Valves in Durban',
        'Family-run plastics supplier in Umbilo, Durban since 2002. PVC, HDPE & LDPE pipes and fittings, valves, tanks, rainwater goods, drainage, borehole casings and custom PVC fabrication.', body)

def about():
    body = page_hero('About', 'About KwaZulu Plastics', 'A family-run plastics supplier and fabricator in Durban since 2002.') + f'''
<section><div class="wrap split">
 <div class="reveal">
  <p class="eyebrow">Our story</p>
  <h2>Built on experience</h2>
  <p>KwaZulu Plastics was founded in 2002 by Mr Jay Shamprasadh, who has more than 40 years of experience in the plastics industry.</p>
  <p>Today we specialise in the manufacture of plastic pipework, valves, tanks and fabrications. We supply the building, civil construction, chemical, air-conditioning and agricultural industries with both locally made and imported products.</p>
  <p>Being a family-run business, we are dedicated to giving our customers a personal level of service that might not be the case elsewhere.</p>
 </div>
 <div class="grid g2 reveal">
  <div class="card"><div class="icon">{I['family']}</div><h3>Family run</h3><p>Personal service from people who know you.</p></div>
  <div class="card"><div class="icon">{I['award']}</div><h3>40+ years</h3><p>Our founder's experience in plastics.</p></div>
  <div class="card"><div class="icon">{I['globe']}</div><h3>Local &amp; imported</h3><p>A wide range from local and overseas makers.</p></div>
  <div class="card"><div class="icon">{I['tools']}</div><h3>We fabricate</h3><p>Custom items made from PVC.</p></div>
 </div>
</div></section>
<section class="alt"><div class="wrap">
 <div class="section-head"><p class="eyebrow">Industries</p><h2>Who we work with</h2><p>Contractors, plumbers, farmers, engineers and businesses in these industries:</p></div>
 <ul class="chips reveal" style="justify-content:flex-start">{''.join(f'<li>{I[i]}{n}</li>' for i, n in INDUSTRIES)}</ul>
</div></section>
{CTA}'''
    return page('about.html', 'About Us | KwaZulu Plastics, Durban',
        'KwaZulu Plastics was founded in 2002 by Jay Shamprasadh, who has 40+ years in the plastics industry. Family-run plastics supplier and fabricator in Umbilo, Durban.',
        body, [crumbs_ld('About', 'about.html')])

def products():
    nav = ''.join(f'<a href="#{c[0]}">{e(c[1])}</a>' for c in CATS) + '<a href="fabrication.html">Custom fabrication</a>'
    secs = ''
    for cid, name, icon, blurb, items in CATS:
        cards = ''.join(f'''<div class="item"><h3>{e(n)}</h3><p>{e(d)}</p><div class="item-actions"><button type="button" class="btn btn-primary btn-sm" data-add="{e(n)}">+ Add to order</button><a href="quote.html?item={e(n.replace(' ', '+').replace('&', '%26'))}">Ask for a price</a></div></div>''' for n, d in items)
        secs += f'''<div class="cat reveal" id="{cid}"><div class="cat-head"><div class="icon">{I[icon]}</div><div><h2>{e(name)}</h2><p>{e(blurb)}</p></div></div><div class="items">{cards}</div></div>'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "KwaZulu Plastics product ranges",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c[1], "url": f"{DOMAIN}/products.html#{c[0]}"} for i, c in enumerate(CATS)]}
    body = page_hero('Products', 'Our products', 'Pipes, fittings, valves, tanks and more. Not sure what you need? Send us your list or a photo and we\'ll help.') + f'''
<section class="alt"><div class="wrap">
 <nav class="cat-nav" aria-label="Product ranges">{nav}</nav>
 {secs}
 <p class="form-note">Sizes and stock change often, so please ask us for current availability and prices.</p>
</div></section>
{CTA}'''
    return page('products.html', 'Products | PVC, HDPE & LDPE Pipes and Fittings | KwaZulu Plastics',
        'PVC pipes and solvent cement fittings, BSP threaded fittings, valves, HDPE and LDPE pipe, compression fittings, rainwater goods, stormwater and sub-soil drainage, cable ducting, borehole casings and copper fittings in Durban.',
        body, [crumbs_ld('Products', 'products.html'), ld])

def fabrication():
    body = page_hero('Fabrication', 'Custom PVC fabrication', 'When a standard fitting won\'t do, we can make it from PVC.') + f'''
<section><div class="wrap split">
 <div class="reveal">
  <p class="eyebrow">Made to order</p>
  <h2>Tell us what you need</h2>
  <p>Alongside our pipes and fittings, KwaZulu Plastics fabricates custom items from PVC for building, chemical, air-conditioning, agricultural and civil projects.</p>
  <h3>How it works</h3>
  <ul class="ticks">
   <li>Send us a sketch, drawing, photo or measurements</li>
   <li>We look at it and give you a quote</li>
   <li>Once you approve, we make it</li>
  </ul>
  <div class="btn-row">
   <a class="btn btn-wa" href="{wa_link('Hi KwaZulu Plastics, I need a custom PVC item made. I will send a sketch/photo.')}" target="_blank" rel="noopener">{I['wa']} Send a sketch on WhatsApp</a>
   <a class="btn btn-outline" href="quote.html?item=Custom+PVC+fabrication">Request a quote</a>
  </div>
 </div>
 <div class="card reveal" style="padding:2.2rem">
  <div class="icon">{I['tools']}</div>
  <h3>Helpful details to include</h3>
  <ul class="ticks">
   <li>What the item is for</li>
   <li>Measurements (length, width, diameter, thickness)</li>
   <li>How many you need</li>
   <li>When you need it by</li>
   <li>Any photos or drawings</li>
  </ul>
 </div>
</div></section>
{CTA}'''
    return page('fabrication.html', 'Custom PVC Fabrication in Durban | KwaZulu Plastics',
        'Need a custom PVC item made? KwaZulu Plastics in Umbilo, Durban fabricates made-to-order items from PVC. Send a sketch or measurements for a quote.',
        body, [crumbs_ld('Fabrication', 'fabrication.html')])

def faq():
    items = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    body = page_hero('FAQ', 'Frequently asked questions', 'Quick answers about KwaZulu Plastics.') + f'''
<section><div class="wrap"><div class="faq prose reveal">{items}</div></div></section>
{CTA}'''
    return page('faq.html', 'FAQ | KwaZulu Plastics, Durban',
        'Answers to common questions about KwaZulu Plastics: where we are, what we sell, custom PVC fabrication, industries we supply and how to get a quote.',
        body, [crumbs_ld('FAQ', 'faq.html'), ld])

def contact():
    people = ''
    for n, role, nums in PEOPLE:
        links = ''.join(f'<a href="tel:{t}">{d}</a>' for d, t in nums)
        people += f'<div class="person"><small>{role}</small><b>{n}</b>{links}</div>'
    body = page_hero('Contact', 'Contact us', 'Call, WhatsApp, email or visit us in Umbilo, Durban.') + f'''
<section><div class="wrap split" style="align-items:stretch">
 <div class="reveal">
  <ul class="contact-list">
   <li><span class="ic">{I['phone']}</span><div><b>Telephone</b><a href="tel:{BIZ['tel_link']}">{BIZ['tel']}</a></div></li>
   <li><span class="ic">{I['wa']}</span><div><b>WhatsApp</b><a href="{wa_link('Hi KwaZulu Plastics, I have an enquiry.')}" target="_blank" rel="noopener">{BIZ['wa_display']}</a></div></li>
   <li><span class="ic">{I['mail']}</span><div><b>Email</b>Sales: <a href="mailto:{BIZ['email_sales']}">{BIZ['email_sales']}</a><br>Accounts: <a href="mailto:{BIZ['email_accounts']}">{BIZ['email_accounts']}</a><br>General: <a href="mailto:{BIZ['email_info']}">{BIZ['email_info']}</a></div></li>
   <li><span class="ic">{I['pin']}</span><div><b>Address</b>{e(BIZ['street'])}<br>{e(BIZ['suburb'])}, Durban, {BIZ['code']}<br><a href="{MAP_LINK}" target="_blank" rel="noopener">Get directions</a></div></li>
   <li><span class="ic">{I['fax']}</span><div><b>Fax</b>{BIZ['fax']}</div></li>
   <li><span class="ic">{I['fb']}</span><div><b>Facebook</b><a href="{BIZ['facebook']}" target="_blank" rel="noopener">KwaZulu Plastics on Facebook</a></div></li>
  </ul>
 </div>
 <div class="map reveal"><iframe src="{MAP_SRC}" title="Map showing KwaZulu Plastics, 81 Sphiwe Zuma Avenue, Umbilo, Durban" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>
<section class="alt"><div class="wrap">
 <div class="section-head"><p class="eyebrow">Our team</p><h2>Speak to the right person</h2></div>
 <div class="people reveal">{people}</div>
</div></section>
{CTA}'''
    return page('contact.html', 'Contact | KwaZulu Plastics, Umbilo, Durban',
        f"Contact KwaZulu Plastics, 81 Sphiwe Zuma Avenue, Umbilo, Durban. Call {BIZ['tel']}, WhatsApp {BIZ['wa_display']} or email {BIZ['email_sales']}.",
        body, [crumbs_ld('Contact', 'contact.html')])

def order():
    opts = ''.join(f'<option value="{e(n)}"></option>' for n in ALL_ITEMS)
    body = page_hero('Order now', 'Order form', 'Build your order line by line, then send it to us on WhatsApp in one tap. We confirm stock, price and delivery before anything is final.') + f'''
<section class="alt"><div class="wrap">
 <form class="card order-form reveal" id="order-form" novalidate>
  <h2>1. Your order</h2>
  <p class="form-note">Choose a product from the list or type your own. Add sizes (e.g. 110mm, 15mm, 90° bend) so we quote the right item. You can also <a href="products.html">add items from our products page</a>.</p>
  <datalist id="product-list">{opts}</datalist>
  <div class="order-lines" id="order-lines" aria-live="polite"></div>
  <p class="field-error" id="lines-error">Please add at least one product with a quantity.</p>
  <div class="form-actions" style="margin-top:.8rem">
   <button type="button" class="btn btn-outline" id="add-line">+ Add another item</button>
   <button type="button" class="btn btn-link" id="clear-order">Clear order</button>
  </div>

  <h2 style="margin-top:2.2rem">2. Your details</h2>
  <div class="form">
   <div class="row">
    <div><label for="o-name">Name <span class="req">*</span></label><input id="o-name" autocomplete="name" required><p class="field-error">Please enter your name.</p></div>
    <div><label for="o-company">Company</label><input id="o-company" autocomplete="organization"></div>
   </div>
   <div class="row">
    <div><label for="o-phone">Phone <span class="req">*</span></label><input id="o-phone" type="tel" autocomplete="tel" required><p class="field-error">Please enter a valid phone number.</p></div>
    <div><label for="o-email">Email</label><input id="o-email" type="email" autocomplete="email"><p class="field-error">Please check your email address.</p></div>
   </div>
   <div class="row">
    <div><label for="o-method">Collection or delivery</label><select id="o-method"><option>Collect from Umbilo</option><option>Delivery — please quote</option></select></div>
    <div><label for="o-area">Delivery address / area</label><input id="o-area" autocomplete="street-address"></div>
   </div>
   <div><label for="o-notes">Notes</label><textarea id="o-notes" style="min-height:90px" placeholder="Anything else we should know, e.g. needed by Friday"></textarea></div>
  </div>

  <div class="order-summary" id="order-summary" hidden></div>
  <div class="form-actions" style="margin-top:1.2rem">
   <button type="button" class="btn btn-wa" id="send-wa">{I['wa']} Send order on WhatsApp</button>
   <button type="button" class="btn btn-navy" id="send-email">{I['mail']} Send by email</button>
  </div>
  <p class="form-note" style="margin-top:1rem">Sending opens WhatsApp (or your email app) with your order filled in — you just press send. Prices and stock are confirmed by our sales team before your order is final. This website doesn't store your details; your order list is kept only in your own browser until you send or clear it. See our <a href="privacy.html">privacy policy</a>.</p>
 </form>
</div></section>'''
    return page('order.html', 'Order Form | KwaZulu Plastics, Durban',
        'Order PVC, HDPE and LDPE pipes and fittings, valves, rainwater goods, drainage and borehole products from KwaZulu Plastics, Durban. Build your order and send it on WhatsApp.',
        body, [crumbs_ld('Order now', 'order.html')])

def quote():
    opts = ''.join(f'<option>{e(c[1])}</option>' for c in CATS) + '<option>Custom PVC fabrication</option><option>Not sure — please advise</option>'
    body = page_hero('Get a Quote', 'Get a quote', 'Tell us what you need. Your message opens in WhatsApp or your email app, ready to send.') + f'''
<section class="alt"><div class="wrap split" style="align-items:start">
 <form class="form card reveal" data-msg="*Quote request — KwaZulu Plastics website*" novalidate>
  <div class="row">
   <div><label for="q-name">Name <span class="req">*</span></label><input id="q-name" data-label="Name" autocomplete="name" required><p class="field-error">Please enter your name.</p></div>
   <div><label for="q-company">Company</label><input id="q-company" data-label="Company" autocomplete="organization"></div>
  </div>
  <div class="row">
   <div><label for="q-phone">Phone <span class="req">*</span></label><input id="q-phone" type="tel" data-label="Phone" autocomplete="tel" required><p class="field-error">Please enter a valid phone number.</p></div>
   <div><label for="q-email">Email</label><input id="q-email" type="email" data-label="Email" autocomplete="email"><p class="field-error">Please check your email address.</p></div>
  </div>
  <div><label for="q-range">Product range</label><select id="q-range" data-label="Range">{opts}</select></div>
  <div><label for="q-products">What do you need? <span class="req">*</span></label><textarea id="q-products" data-label="Items" required placeholder="e.g. 20 x 110mm PVC pipe, 10 x 110mm 90° bends"></textarea><p class="field-error">Please tell us what you need.</p></div>
  <div><label for="q-area">Delivery or collection area</label><input id="q-area" data-label="Area"></div>
  <div class="form-actions">
   <button type="button" class="btn btn-wa" data-send="wa">{I['wa']} Send on WhatsApp</button>
   <button type="button" class="btn btn-navy" data-send="email">{I['mail']} Send by email</button>
  </div>
  <p class="form-note">This website doesn't store your details. Your message goes straight to our sales team. See our <a href="privacy.html">privacy policy</a>.</p>
 </form>
 <div class="reveal">
  <h2>Prefer to talk?</h2>
  <ul class="contact-list">
   <li><span class="ic">{I['phone']}</span><div><b>Office</b><a href="tel:{BIZ['tel_link']}">{BIZ['tel']}</a></div></li>
   {''.join(f'<li><span class="ic">{I["phone"]}</span><div><b>{n} ({r})</b>' + ' / '.join(f'<a href="tel:{t}">{d}</a>' for d, t in nums) + '</div></li>' for n, r, nums in PEOPLE if r == 'Sales')}
   <li><span class="ic">{I['mail']}</span><div><b>Email</b><a href="mailto:{BIZ['email_sales']}">{BIZ['email_sales']}</a></div></li>
  </ul>
  <p class="form-note" style="margin-top:1.5rem">Tip: you can also send a photo of the part you need on WhatsApp.</p>
 </div>
</div></section>'''
    return page('quote.html', 'Get a Quote | KwaZulu Plastics, Durban',
        'Request a quote for PVC, HDPE and LDPE pipes, fittings, valves, rainwater goods, drainage, borehole casings or custom PVC fabrication from KwaZulu Plastics, Durban.',
        body, [crumbs_ld('Get a Quote', 'quote.html')])

def privacy():
    body = page_hero('Privacy policy', 'Privacy policy', 'How we handle your personal information (POPIA).') + f'''
<section><div class="wrap prose">
 <p>KwaZulu Plastics respects your privacy and follows the Protection of Personal Information Act (POPIA).</p>
 <h2>What this website collects</h2>
 <p>This website does not store any personal information. It uses no tracking, analytics or advertising cookies. When you use the quote form, your details are placed into a WhatsApp message or email on your own device. Nothing is sent until you choose to send it. If you build an order, the list of products (not your personal details) is kept only in your own browser so it isn't lost while you browse; clearing the order or your browser data removes it.</p>
 <h2>How we use your information</h2>
 <p>When you contact us, we use your details only to answer your enquiry, prepare quotes, and supply and invoice your order. We do not sell or share your information with anyone for marketing.</p>
 <h2>Third-party services</h2>
 <ul><li>WhatsApp and your email provider handle messages you choose to send us.</li><li>The map on our contact page is provided by Google Maps.</li></ul>
 <h2>Your rights</h2>
 <p>You may ask what personal information we hold about you, and ask us to correct or delete it. Email <a href="mailto:{BIZ['email_info']}">{BIZ['email_info']}</a> or call {BIZ['tel']}.</p>
 <p>If you are not happy with how we handled your information, you may contact the Information Regulator of South Africa.</p>
</div></section>'''
    return page('privacy.html', 'Privacy Policy | KwaZulu Plastics',
        'Privacy policy for the KwaZulu Plastics website, in line with POPIA. This website stores no personal information.', body)

def notfound():
    body = page_hero('Page not found', 'Page not found', 'Sorry, we couldn\'t find that page.') + '''
<section><div class="wrap"><div class="btn-row"><a class="btn btn-primary" href="index.html">Go to the home page</a><a class="btn btn-outline" href="products.html">See our products</a></div></div></section>'''
    return page('404.html', 'Page not found | KwaZulu Plastics', 'The page you were looking for could not be found.', body)

# ---------------------------------------------------------------- write
PAGES = {'index.html': home, 'about.html': about, 'products.html': products, 'fabrication.html': fabrication,
         'faq.html': faq, 'contact.html': contact, 'quote.html': quote, 'order.html': order, 'privacy.html': privacy, '404.html': notfound}

def main():
    import hashlib, base64, re
    if LIVE:
        if os.path.exists(OUT): shutil.rmtree(OUT)
        os.makedirs(OUT)
        shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(OUT, 'assets'))
        shutil.copy(os.path.join(ROOT, '_build', 'htaccess.live'), os.path.join(OUT, '.htaccess'))
    for slug, fn in PAGES.items():
        out = fn()
        if not LIVE and slug == '404.html':
            # GitHub Pages serves 404.html from any path: use absolute asset paths there
            base = '/kwazulu-plastics-website/'
            out = re.sub(r'(href|src|srcset)="(?!https?:|mailto:|tel:|#|/)', lambda m: f'{m.group(1)}="{base}', out)
        with open(os.path.join(OUT, slug), 'w', encoding='utf-8') as f:
            f.write(out)
    robots = (f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n" if LIVE else "User-agent: *\nDisallow: /\n")
    with open(os.path.join(OUT, 'robots.txt'), 'w') as f: f.write(robots)
    if LIVE:
        urls = ''.join(f'<url><loc>{DOMAIN}/{"" if s == "index.html" else s}</loc><lastmod>{TODAY}</lastmod></url>' for s in PAGES if s != '404.html')
        with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    print('Built', len(PAGES), 'pages ->', OUT, '(LIVE)' if LIVE else '(preview)')

if __name__ == '__main__':
    main()
