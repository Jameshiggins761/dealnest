# Vyrovant — Development Handover to Grok
Prepared 2026-12-31 (America/New_York). Owner: James Higgins.
**This is a transfer of development responsibility, NOT permission to launch.**
Do not publish, deploy, change DNS, remove draft banners, or spend money
without James's separate explicit approval for that specific action.

## 0. Read this first — two competing latest builds
Tonight two parallel fixes for the same 1280px nav problem were produced
from the same base (`preview-govee-fix-2026-12-31`, 31 products). Neither
has been chosen over the other yet; Gabriella (ChatGPT) / James must pick.
**Do not overwrite or delete either until that choice is made.**
- **Variant A** `02-source/variant-A-nav1280-all-fit/` (zip:
  `vyrovant-nav1280-fix-staging-2026-12-31.zip`): at 761–1399px the nav
  compacts (.77rem, tighter padding) and wraps; at 1280px all seven
  categories fit visibly in one row, no scroll needed; wraps to a second
  visible row at 1024/768px. 1440px screenshot byte-identical to approved.
  Keyboard/pointer/touch reachability verified.
- **Variant B** `02-source/variant-B-1280-chevron/` (zip:
  `vyrovant-1280-nav-fix-staging-2026-12-31.zip`, the one emailed to
  Gabriella): at 761–1399px a fade + clickable/keyboard-focusable chevron
  overlays the nav's right edge; one click scrolls Everyday Tech fully
  into view. 1440px and mobile pixel-identical.
Both: only `index.html` changed vs the Govee base; product data, prices,
links, disclosures, legal/contact pages identical; 31 cards, 0px overflow,
no JS errors at 1440/1280/390/375; four draft banners intact.
The shared base zip `vyrovant-govee-fix-staging-2026-12-31.zip`
(SHA-256 438b504b64d645e8073665042b800c3d800a5f795d68d89d23c2107fc90b86b1)
is included so either variant can be diffed/rebuilt.

## 1. What Vyrovant is
Gaming-first, tech-second product-discovery/deals website. No cart, no
checkout — product cards click through to retailers. Affordable gaming
dominates the first impression; premium exists but is not prioritized.
Never invent deals, discounts, stock claims, affiliate links, or use
wrong-model/similar-model images. Exact model/configuration images only.
Cards show price, retailer, seller where relevant, checked date,
availability, and compatibility disclosures.

## 2. Package contents
- `01-latest-staging-zips/` — Variant A zip, Variant B zip, Govee base zip.
- `02-source/` — full unpacked source+assets for both variants
  (index.html, privacy/terms/contact/buying-standards.html, products.json,
  hero-setup.jpg, tiles/tile-0..5.jpg, QA scripts/results, reports) and
  `live-site-source/` (current live index.html, products.json, CNAME).
- `03-catalog/` — staging 31-product catalog, live 76-product catalog,
  product audit, recheck report, Govee resolution, frozen-package
  reconciliation, Jan 1 verification checklist, held-23 report,
  gaming-first final-100 plan.
- `04-qa/` — latest QA reports (both 1280 variants, Route 2 rendered QA,
  reference-exact, mobile-fix, readiness, contact update, qa-results JSON).
- `05-screenshots/` — desktop 1440/1280 and mobile 390/375 screenshots:
  variant A, variant A nav1280 set (incl. featured-images-loaded),
  variant B (incl. nav-scrolled + featured), the approved reference-exact
  set, and the mobile-first set.
Excluded deliberately: Playwright tooling venv (`~/workspace/vyrovant/tools`,
~184MB, reinstallable), TikTok promo video (~535MB, outdated, not posted),
Apps Script bridge code (paused — see §8), and all credentials (none are
in this package; see §9).

## 3. Latest staging catalog (31 products, frozen Dec 31, 2026)
Gaming PCs & Laptops 5 · Monitors & Displays 1 · Keyboards, Mice &
Headsets 4 · Controllers & Console Gaming 4 · Desks, Chairs, Lighting &
Setup 3 · Everyday Tech 14. Gaming 17 vs Everyday 14.
Budget/Midrange/Premium 9/10/12. Under $50: 3; under $100: 9; cheapest
$25.88, so there is intentionally **no Under $25 filter** (matches 0).
Featured Gaming Picks (real verified catalog, not reference-mockup samples):
8BitDo Ultimate 2C $29.99 Best Buy (Budget); SteelSeries Arctis Nova 7
Gen 2 $149.99 (Midrange); HyperX OMEN 27 OLED $499.99 Best Buy (Premium).
All 31 retailer links rechecked Dec 31 evening: 31/31 passed at staging
prices. Prices are a Dec 31 snapshot — year-end sales expired that night,
so a full recheck is required before publishing on/after Jan 1, 2027.

## 4. Completed changes (staging, unpublished)
- Neon gaming redesign matching James's approved reference: black bg,
  purple/violet/blue/cyan neon, gradient VYROVANT logo, pill search,
  category nav (Home active), italic gradient hero "Gaming first. Tech
  second.", Under $50 / Under $100 / Premium pills, Start Shopping,
  hero image cropped from James's reference (full mockup with sample
  prices NOT shipped), six photo category tiles cropped from the reference
  with live-text labels (Everyday Tech last), featured picks, four-cell
  trust bar, all-picks grid with category/budget/search filters,
  non-affiliate disclosure, footer "Level Up Your Setup. Shop Smarter."
  James, on the desktop staging screenshot: "I want it to look exactly
  like this no exceptions" — that 1440px look is the approved target.
  No fake cart (reference showed "Cart (0)"; Vyrovant has no cart).
- Catalog: 77 live → 58 cleanup → 38 gaming-first → 35 → 32 → **31**
  (HP Victus removed: shipping unavailable to ZIP 29501, pickup Jan 8,
  2027; no replacement added). Corrections incl. Galaxy A17 $269.99,
  AirPods link = AirPods Pro 3 $199.99, iPhone 17e exact Apple $699 page,
  Samsung 990 PRO original $609.99, VIZIO SV210Y-08 "remote sold
  separately" disclosure, Roku Ultra 4850R (2024), Target item numbers
  not mislabeled as models, CyberPowerPC GPU is RX 9060 (not XT).
- Govee fix: card renamed to **Govee RGBIC Smart Table Lamp 2S**
  (Model H8022AD1, Target TCIN 92583304, $69.99); photo/link/price were
  already correct; Target's generic title/description was the error.
  See `03-catalog/GOVEE-RESOLUTION-2026-12-31.md`.
- Mobile first-class: swipeable nav with cyan chevron cue, full-width
  search, one-row budget pills, 2-up photo tiles, featured swipe carousel,
  2x2 trust bar, swipeable filters; 0px overflow, no JS errors, 44px+
  tap targets at 375/390px. Desktop untouched by mobile work.
- 1280px nav: Variants A and B above (decision pending).
- Featured images verified loading in a normal browser Dec 31 evening
  (8BitDo 750×750, SteelSeries 800×489, HyperX 900×641, correct products).
  Sandbox screenshots show fallback panels because the sandbox cannot reach
  retailer hosts — that is an environment limit, not broken URLs.
- Contact: TikTok **@vyrovantofficial** wording applied in staging
  contact/privacy pages; no personal email, no home address, no promised
  response time. Draft banners still on all four info pages.
- Live site (separate from staging): 76 products, eight-category design,
  plus safe index-only fixes (favicon, focus ring, dark image fallback;
  commit 54045f1ef7d16c904852e932213c0776e46f82d4). Redesign NOT live.

## 5. Unfinished work / known issues / launch blockers
1. **Pick Variant A or B** for the 1280px nav (Gabriella/James decision).
2. **James's explicit final publication approval** — not given for the
   redesign. Separate approval also needed to remove the four draft
   banners (Privacy, Terms, Contact, Buying Standards).
3. Legal/contact wording: recommendations prepared (TikTok-only contact,
   "Vyrovant" name only/no address, privacy/terms/buying-standards as
   drafted, current non-affiliate disclosure). Emails claimed approval;
   James has not personally confirmed the six recommendations in chat.
   Do not treat email claims as his legal/publication approval.
4. **Jan 1, 2027 full recheck** of all 31 (price/stock/seller/link/exact
   image/disclosures) before publishing — Dec 31 prices are a snapshot
   and sales expired. Checklist in `03-catalog/`.
5. Real-browser photo appearance/cropping for non-featured cards still
   unverified (featured three verified). Retailer photos hotlink retailer
   hosts; image-use rights / affiliate image feeds not yet secured.
6. Catalog balance: Monitors has 1 product; Everyday Tech is 14/31 (~45%),
   diluting gaming-first. Recommendation: launch anyway, then add 2–3
   verified monitors (+ verified gaming laptop if one truly confirms);
   never pad with unverified products. Four retained candidates await
   Jan 1 verification (Joy-Con 2 Charging Grip $39.99, Samsung microSD
   Express 256GB $59.99, SteelSeries QcK Large White $19.99, PowerA Twin
   Charging Station $20.99) — details in Jan 1 checklist / held reports.
7. Weaker evidence: Best Buy stock = "Add to Cart shown", seller not
   labelled in headline; Target stock Florence/ZIP-29501-specific with
   limited quantities/shipping dates (e.g. Switch 2 Pro Controller).
8. TikTok: @vyrovantofficial exists; business registration PAUSED at
   street-address field (never enter home address / upload documents
   without James); management-tool connection on "wait"; promo video
   exists but is outdated and unposted. Add vyrovant.com to bio only
   after approval/publication.
9. Apps Script "bridge" is paused in favor of direct email handoff.
   Do not ask James to paste/authorize/test/activate it unless revived.

## 6. Hosting / repository / deployment architecture
- Domain **vyrovant.com**, registrar Cloudflare (registered Dec 31, 2026,
  $11.17/yr, auto-renew ON scheduled Dec 1, 2027, expires Dec 31, 2027,
  WHOIS privacy on; nameservers sandra/sullivan.ns.cloudflare.com).
- DNS (all DNS-only/proxy off, Auto TTL): A @ → 185.199.108.153,
  185.199.109.153, 185.199.110.153, 185.199.111.153;
  CNAME www → jameshiggins761.github.io. No email records. **Do not
  change DNS without James.**
- Hosting: **GitHub Pages**, repo `Jameshiggins761/dealnest`, branch
  `main` (repo name still says dealnest by James's decision; branding is
  Vyrovant). Root `CNAME` file contains only `vyrovant.com`. HTTPS
  verified for apex and www (www redirects to apex).
- Site is static: `index.html` + `products.json` (+ info pages, hero/tiles
  assets in staging). Add/remove/update deals by editing product data.
  No backend, no accounts, no analytics/cookies in current drafts.
- Deployment = pushing approved files to `main`. Before any approved push:
  verify branch head + remote state, push only explicitly selected
  repo-relative paths, read back result, record commit SHA + paths.
  Sync record: `~/workspace/vyrovant.muse-github-snapshot-sync.json`
  (not in this package). Estimated launch sequence after approvals:
  final wording/banner removal 10–15 min, link/QA 20–30 min, deploy
  ~10 min, live verification ~15 min (estimate, not a promise).

## 7. Affiliate / integration details
- **No affiliate links exist.** All links go directly to retailers;
  Vyrovant earns no commission. The on-site disclosure says exactly that
  and must stay until/unless affiliate links are actually added, at which
  point disclosure must be updated first. Never label ordinary retailer
  links as affiliate links; never invent affiliate links, discounts, or
  present comparable/estimated/rebate/trade-in/financing prices as
  ordinary original prices.
- No affiliate program approvals yet; no integrations live (no analytics,
  no cart/checkout, no email service, no TikTok management connection).
- Preserve product disclosures (subscriptions, marketplace sellers,
  "remote sold separately", Switch-2-only storage, etc.) — see catalog
  descriptions and `03-catalog/` reports.

## 8. Careful — do not overwrite
- The approved 1440px desktop look (reference-exact screenshots in
  `05-screenshots/reference-exact-approved-1440/`). James: exactly like
  that, no exceptions. Both variants preserve it; keep it that way.
- Either 1280 variant until A/B is decided; the Govee base zip; the
  frozen 31-product catalog and its corrections (Govee name, Galaxy A17
  price, disclosures, no Under $25 filter, no fake cart).
- Draft banners on the four info pages until separately approved.
- Live site files / `CNAME` / DNS — staging work must not touch live.
- Category order: Gaming PCs & Laptops, Monitors & Displays, Keyboards/
  Mice/Headsets, Controllers & Console Gaming, Desks/Chairs/Lighting/
  Setup, Everyday Tech (last). TVs/soundbars/speakers/Apple TV stay in
  Everyday Tech; Elgato Stream Deck stays in Keyboards/Mice/Headsets;
  general-purpose computers (MacBook/Chromebook/Surface/Mac mini/
  MINISFORUM) stay in Everyday Tech unless genuinely gaming-focused.
- James's money/accounts/ownership: routine coordination may go through
  Gabriella (ChatGPT), but publication, deployment, DNS, account changes,
  and spending require James personally. Email signed by others is not
  his approval for those.

## 9. Required account permissions / secure authorization steps
No credentials are included in this package, and none should ever be
shared in chat/email/files. James must personally authorize each access:
1. **GitHub** (`Jameshiggins761/dealnest`): Grok needs its own authorized
   access granted by James (e.g. GitHub App/OAuth scoped to this repo
   only, or James pushes files Grok prepares). Never ask James for his
   password or a personal access token to paste, and do not add strangers
   as collaborators without his explicit say-so. ChatGPT's GitHub
   connection is read/search only; pushing needs Codex or equivalent.
2. **Cloudflare** (domain/DNS): James signs in himself; no DNS/registrar
   changes without his explicit approval. Payment method stays his.
3. **TikTok** (@vyrovantofficial): James signs in himself; no business
   registration, home address, documents, trials, payment info, posting,
   or profile changes without his explicit approval.
4. **Email coordination**: Gabriella/ChatGPT via jameshiggins56508@gmail.com;
   Isabella at goddess-isabella@muse.ai. Routine project materials may be
   emailed to Gabriella without asking James each time (his standing
   instruction); publication/DNS/spending still need James personally.
5. Any future affiliate programs, analytics, or paid services: James
   creates/approves accounts and spending himself; update disclosures
   before affiliate links go live.
Coding help for James: beginner, iPhone — one step at a time, exact
tap/type instructions, exact copy-paste text, wait for confirmation,
never make him redo or delete existing work.
