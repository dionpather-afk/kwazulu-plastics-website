# KwaZulu Plastics — Website

New website for **KwaZulu Plastics**, Umbilo, Durban, built by **Talent Learn Consult (TLC)**.
This GitHub repository is the single source of truth for the site.

- **Preview (mock-up) link:** https://dionpather-afk.github.io/kwazulu-plastics-website/
- **Future live domain:** https://kwazuluplastics.co.za (client's existing domain — currently a 2015 PHP site by sawebs.co.za)
- **Delivery route:** TLC Website Delivery Blueprint, Route B (code-first): GitHub Pages preview → client approval + deposit → hosting → deploy → client sign-off → Dion's go-ahead → live.

## What's in it (v2.0 — online shop)
- **Shop** (`products.html`): 29 products in 5 ranges, search by name, size or **part number**, filter, sort.
- **Product pages** (one per product): size picker, price per size, part number per size, specifications table,
  quantity, Add to cart / Buy now, WhatsApp question, related products, **Spin in 3D** live model.
- **Cart drawer** on every page, free-delivery progress, "send this cart on WhatsApp".
- **Checkout** (3 steps): details → collect / Durban / KZN / national-on-quote → PayFast, bank transfer or WhatsApp.
- **Order confirmation** with order number (KZP-YYMMDD-XXXX) and next steps.
- **3D**: home-page hero of floating pipes & fittings (drag to spin) and 3D product pictures, all drawn in code
  (`assets/js/parts3d.js`, three.js MIT — no paid models, no stock photos).
- Floating WhatsApp button on every page. Trust pages: Terms of sale, Delivery & returns (drafts), Privacy.
- Pages: Home · Shop · 29 product pages · Fabrication · About (incl. the client's own "Our pledge") · FAQ · Contact · Quote · Checkout · Order complete · Terms · Delivery & returns · Privacy · 404

## Preview vs live
- **Preview (GitHub Pages, now):** PayFast is *simulated* (a clearly-labelled "Preview mode" box, no money moves). Orders stay in the
  customer's browser; WhatsApp orders open a real WhatsApp message.
- **Live (Xneelo, phase 2 — after the client says yes):** `checkout` posts to `api/order.php`, which saves the order, builds the signed
  PayFast form (client's own PayFast account, keys only in `config.local.php` on the server, never in Git), receives PayFast's
  payment notification (ITN), emails the order to sales@, and gives staff an orders/delivery admin. Reuses TLC's Billionaire shop engine
  (`dionpather-afk/chris-store`: `app/lib/payfast.php`, orders, admin).

## Indicative prices (researched 7 Dec 2026)
The preview shows **indicative** South African market prices, not KwaZulu Plastics' own. Anchor prices below are real online listings;
other sizes are scaled from them (estimated). Every product page says the final price is confirmed by KwaZulu Plastics.

| Item | Listed price | Source |
|---|---|---|
| SV pipe 110 mm × 6 m | R491.62 | PriceCheck (Noag's Market) |
| PVC pipe 50 mm × 6 m | R149 | Leroy Merlin SA |
| SV 90° bend 110 mm | R65.50 | PriceCheck (abassa) |
| SV single socket 110 mm | R26 | PriceCheck |
| PVC ball valve 25 mm | R56 | Leroy Merlin SA |
| HDPE pipe 20 mm × 100 m / 50 mm × 100 m | R815 / R3 350 | Mercury Build It |
| LDPE pipe 20 mm × 100 m | R837 | Bob Shop |
| Compression coupling 25 mm | R40 | Geewiz |
| Copper pipe 15 mm / 22 mm × 5.5 m | R345 / R610 | Mercury Build It |
| Copper pipe 28 mm × 5.5 m | R755 | Leroy Merlin SA |
| uPVC downpipe 3 m | R134 | Leroy Merlin SA |
| PVC underground pipe 110 mm × 2 m | R179 | Leroy Merlin SA (scaled to 6 m) |
| 50 mm PVC conduit per length | R142 | PriceCheck (Online Electrical) |
| Borehole casing | R200–R700 per metre | Kandua cost guide (scaled per 5.8 m) |

## Pictures
Product pictures are 3D "studio" catalogue shots (several sizes per product) drawn in code: `python3 _build/render_studio.py`
(needs Playwright). Old site photos were 167×100 px, too small to use. Swap in real photos later by replacing `assets/img/p/<slug>.webp`.

## Data to replace before going live
`_build/catalog.py` holds the catalogue. `DEMO_PRICES = True` and `PLACEHOLDER_SKUS = True` show "demo price" / "placeholder" tags.
Swap in the client's price list, part numbers and specs, set both to `False`, run `python3 _build/render_products.py` if products change,
then `python3 _build/build.py`. Delivery fees and the free-delivery threshold are also demo values (`DELIVERY`, `FREE_DELIVERY_OVER`).

## Look & feel
Navy `#002e68` taken from the client's existing logo, PVC blue `#1689d8`, clean white/grey. Font: Inter (self-hosted, SIL OFL).
Logo (v2.2 proposal, Dion chose concept 3): KwaZulu-Natal map with a water drop and a dot on Durban, plus an Inter wordmark. Map traced from public district boundary data (click_that_hood south-africa.geojson). Source files: `_build/logo/`. Old logo kept in `assets/img/old-logo/` for rollback. **Client must approve the new logo before go-live.**
Hero picture: a drawn (SVG) illustration of pipes and fittings — no stock photos.

## Content sources
All business facts come from the client's current website (kwazuluplastics.co.za, checked 7 Dec 2026):
founding year 2002, founder Mr Jay Shamprasadh (40+ years' experience), industries, product list, address, phone numbers, emails.
Product descriptions are short plain explanations of each product type — no sizes, prices or stock claims except the
50–160mm cable bends, which the old site lists.

## Fixed from the old site
- Sales email typo on the old site (`sales@kwazulupastics.co.za` — missing "l") is corrected to `sales@kwazuluplastics.co.za`.
- Old Gallery page returns a server error (HTTP 500) — no gallery on the new site until the client sends photos.
- Old CAPTCHA enquiry form replaced by a WhatsApp / email quote form (no server, nothing stored).
- 2015 footer, fixed-width layout → current year, mobile-first layout.

## ⚠️ To confirm with the client before going live
| Item | Status |
|---|---|
| WhatsApp number for the site | Using Jay's 083 660 0466 — confirm it's on WhatsApp and he wants enquiries there |
| `sales@kwazuluplastics.co.za` mailbox | Confirm it exists (old site linked a misspelt address) |
| Business hours | Not shown — ask client |
| Social media | Facebook link removed 7 Dec 2026: the old page shows "This content isn't available". Add their current Facebook/Instagram once they confirm them |
| Fax numbers | Only 086 236 2676 shown; old site also listed 031 306 8770 — confirm which are still used |
| Product photos / gallery | Old photos are tiny (167×100 px). 3D pictures used for now; real photos can be added later |
| **Price list, part numbers, specs** | Their website has none (checked 7 Dec 2026). Ask for a stock/price export (Excel) |
| **Delivery fees** | Demo: collect free, Durban R350, KZN R650, national on quote, free Durban over R5 000 |
| **PayFast account** | Client's own merchant account (merchant ID, key, passphrase) — phase 2 |
| **Bank details for EFT** | From the client — phase 2 |
| **VAT status** | Are prices VAT-inclusive? Are they VAT registered? |
| Terms / Delivery & returns pages | Drafts by TLC — client to approve |
| Certifications / brands stocked | None listed — add if client provides |

## How to edit / build
All pages are generated from `_build/build.py` (business details and product list are at the top).
```bash
python3 _build/build.py          # preview build (noindex) into the repo root → GitHub Pages
python3 _build/build.py --live   # live build into _dist/ (indexable, sitemap, .htaccess)
```
Styles: `assets/css/style.css` · Behaviour: `assets/js/main.js`, `assets/js/shop.js` · 3D: `assets/js/parts3d.js`, `hero3d.js`, `viewer3d.js` · Shop pages: `_build/shop_pages.py` · Catalogue: `_build/catalog.py`
Bump `ASSET_V` in `build.py` on every release so browsers fetch the new CSS/JS.

## Forms
Quote form builds a pre-filled WhatsApp message (to 083 660 0466) or email (to sales@). No server, database or secrets.
Product "Ask for a price" links pre-fill the form with the product name (`quote.html?item=...`).

## Security
- Static site only — no server code, passwords or API keys.
- Content-Security-Policy allows only this site's own scripts plus the Google Maps embed.
- Preview build is `noindex` and robots.txt blocks crawling, so Google won't index the mock-up.
- Live `.htaccess`: https + no-www redirects, HSTS, nosniff, frame and referrer policies, hidden files blocked.

## Rollback plan
Every change is a Git commit; each release is tagged as a branch (`release/v1.0-preview`, …).
Roll back: `git checkout release/<version> -- .` then commit and push to `main` (GitHub Pages redeploys in about a minute).
On the live server: keep a zip backup of the current live files before every deploy and re-upload it to roll back.

## Release history
| Version | Date | Notes |
|---|---|---|
| v1.0-preview | 7 Dec 2026 | First mock-up on GitHub Pages |
| v1.1-preview | 7 Dec 2026 | WhatsApp order form |
| v2.2-preview | 7 Dec 2026 | New logo (KZN map + water drop), favicon, share image |
| v2.1-preview | 7 Dec 2026 | Indicative SA market prices (researched), studio-style 3D catalogue pictures |
| v2.0-preview | 7 Dec 2026 | Full online shop: catalogue with sizes, part numbers & specs, cart, checkout (PayFast simulated), delivery options, order confirmation, 3D hero + 3D product pictures and live 3D viewer |
