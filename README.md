# CouponDepots: static site (GitHub Pages)

Premium rebuild of coupondepots.info. Every coupon is on the homepage, each vendor has its own guide page, and the SEO/AEO setup is built in.

## Deploy
1. Create a GitHub repo (e.g. `coupondepots`) and upload the **contents of `site/`** to the repo root.
2. Settings → Pages → Deploy from branch `main` / root. Custom domain: `coupondepots.info` (the CNAME file is included). Enforce HTTPS.
3. GoDaddy DNS: A records for `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153; CNAME `www` → `<your-github-user>.github.io`. Remove the Airo/GoDaddy website A record first.
4. Google Search Console: verification meta is kept. Resubmit `https://coupondepots.info/sitemap.xml`.

## New codes arrive automatically
A Claude scheduled task reads the Awin promo emails each morning and updates `promos.json`; the deploy builds the site from `source.zip` + `promos.json` on every push and once a day. Rules, format and help: [automation/README.md](automation/README.md).

## Add a new store
Add it to `brands` in `promos.json` (with a real product photo from its own site), or to `stores.json` inside `source.zip`. The home page, store page, calculator, sitemap, llms.txt and schema update on the next deploy.

## Home page (January 2027)
"What's in your cart?" works out the best code from each offer's `calc` rule (`static/assets/app.js`). Below it: the board of codes, sales with no code, company registration (`START` in `build.py`), UAE and Saudi codes, then stores with no code.

## Amazon picks (Amazon Associates, tracking ID `coupondepotsbf-20`)
Homepage section `#amazon-picks` (first 4 products) and the full page `/amazon-deals/` (all products, grouped by category).

To add or swap a product, edit `AMAZON_PICKS` in `build.py`:
- `asin`: the 10-character code after `/dp/` in the Amazon product URL.
- `photo`: a real Unsplash stock photo id (the part after `photo-` in an images.unsplash.com URL) shown on the card as an illustrative image. Amazon's own product photos may only be displayed through Amazon's API (Creators API), never copied or hotlinked from `m.media-amazon.com`. Help: [Unsplash license](https://unsplash.com/license).
- `img`: optional Amazon image id, not shown on the site (kept for when API access arrives).
- `cat`: one of `home`, `hair`, `gifts`, `office` (labels live in `AMAZON_CATS`).
- Bump `AMAZON_UPDATED` / `AMAZON_UPDATED_HUMAN`, then run `python3 build.py`.

Rules ([Amazon Associates Operating Agreement](https://affiliate-program.amazon.com/help/operating/agreement)): no prices, % off or star ratings (only allowed via Amazon's Product Advertising API, which unlocks after 3 sales); no coupon codes for Amazon items; keep the line "As an Amazon Associate I earn from qualifying purchases." visible. Change the tag in one place: `AMAZON_TAG`.

## Included
- One-page coupon board with filter/search, tap-to-copy codes
- 6 store guides (`/store/{brand}-coupon-code/`), 4 blog guides, About, How we verify, Disclosure, Contact, Privacy, Terms
- JSON-LD: Organization, WebSite + SearchAction, WebPage, BreadcrumbList, FAQPage, BlogPosting, ItemList
- sitemap.xml (indexable pages only), robots.txt (AI crawlers allowed), llms.txt, a real 404.html
- Redirect pages for every old Airo URL, so no old links break
- Lazy-loaded responsive images (hero images load eagerly with fetchpriority), no frameworks, ~25 KB CSS+JS
- All 6 Awin affiliate links preserved exactly, with rel="sponsored nofollow"; Impact UTT script kept
