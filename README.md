# KwaZulu Plastics — Website

New website for **KwaZulu Plastics**, Umbilo, Durban, built by **Talent Learn Consult (TLC)**.
This GitHub repository is the single source of truth for the site.

- **Preview (mock-up) link:** https://dionpather-afk.github.io/kwazulu-plastics-website/
- **Future live domain:** https://kwazuluplastics.co.za (client's existing domain — currently a 2015 PHP site by sawebs.co.za)
- **Delivery route:** TLC Website Delivery Blueprint, Route B (code-first): GitHub Pages preview → client approval + deposit → hosting → deploy → client sign-off → Dion's go-ahead → live.

## Pages (9)
Home · About · Products · Custom Fabrication · FAQ · Contact · Get a Quote · Privacy Policy (POPIA) · 404

## Look & feel
Navy `#002e68` taken from the client's existing logo, PVC blue `#1689d8`, clean white/grey. Font: Inter (self-hosted, SIL OFL).
Logo: the client's own logo, cleaned up with a transparent background (navy and white versions).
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
| Twitter/X | Left off (account not checked); Facebook link kept — confirm it's still active |
| Fax numbers | Only 086 236 2676 shown; old site also listed 031 306 8770 — confirm which are still used |
| Product photos / gallery | Old photos are tiny (167×100 px). Ask client for photos of stock, shop and fabrication work |
| Certifications / brands stocked | None listed — add if client provides |

## How to edit / build
All pages are generated from `_build/build.py` (business details and product list are at the top).
```bash
python3 _build/build.py          # preview build (noindex) into the repo root → GitHub Pages
python3 _build/build.py --live   # live build into _dist/ (indexable, sitemap, .htaccess)
```
Styles: `assets/css/style.css` · Behaviour: `assets/js/main.js` · Images: `assets/img/`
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
