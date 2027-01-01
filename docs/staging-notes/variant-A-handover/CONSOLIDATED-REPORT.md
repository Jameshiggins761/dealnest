# Vyrovant consolidated staging report — December 31, 2026

Staging only, unpublished. The live site, deployment, and DNS were not touched in this pass, and no money was spent. James alone approves publication, deployment, DNS/live changes, purchases, and paid services.

This package consolidates the cleanup, full recheck, launch-readiness, and independent-audit staging passes that followed the 77-product handoff (57 in Everyday Tech). It is the current staging build, not a partial patch list.

## Final counts

Total: **32** (was 77). Approved six-category order preserved, Everyday Tech last and labelled "Supporting category"; the default All view renders gaming categories first.

1. Gaming PCs & Laptops: 6
2. Monitors & Displays: 1
3. Keyboards, Mice & Headsets: 4
4. Controllers & Console Gaming: 4
5. Desks, Chairs, Lighting & Setup: 3
6. Everyday Tech: 14

Gaming categories combined: 18 vs Everyday Tech 14 — gaming-first balance achieved without padding. Budget tiers: Budget 9 / Midrange 10 / Premium 13; every label matches its calculated tier.

Local validation of this exact package: products.json parses, 32 products, no duplicate IDs/names/links/image URLs, no missing id/category/name/price/retailer/seller/checked/link/image/availability fields, all checked dates 2026-12-31, removed Alienware/Odyssey/Fitbit/Wyze/Ring/AirTag absent from data and HTML, index.html and products.json serve HTTP 200 locally with 32 products.

## Removed (45) and why

Lifestyle / home / personal-care, not meaningfully gaming or tech (19): Ninja Blast blender; Waterpik flosser; Levoit air purifier; Sunbeam heated blanket; Withings scale; Hatch Restore 3; Theragun Mini Plus; Ninja CREAMi; Shark air purifier; Dyson V15 vacuum; Breville espresso machine; Hydro Flask; Samsonite carry-on; Oral-B toothbrush; Philips Sonicare toothbrush; Shark FlexStyle; CeraVe moisturizer; Braun shaver; Stanley tumbler.

Duplicate / overlapping premium phone, TV, audio, computing, streaming, wearable, and accessory choices trimmed so Everyday Tech stays secondary (20): Apple iPhone 17; Samsung Galaxy S26 Ultra; Samsung Galaxy Z Fold8 Ultra; Yamaha MusicCast 20; Sonos Arc Ultra; Sony BRAVIA 7 II TV; LG C6 OLED TV; Apple Watch Series 12; Apple Pencil Pro; Apple Mac mini M6; Motorola moto g 2026; Samsung Galaxy S26 FE; TCL 65-inch QM51L TV; Samsung Neo QLED QN90H TV; Samsung Q-Series soundbar; Apple TV 4K; Bose QuietComfort headphones; Oura Ring 4; Peak Design Tech Pouch; Apple AirTag 4-pack.

Generalist home/lifestyle tech that does not complement a gaming setup (3): Wyze Cam v4; Ring Battery Doorbell 2K; Apple AirTag 1-pack.

Trust/availability removals after the December 31 live recheck (3):
- Alienware DA15265 ($997.99, Walmart Marketplace, third-party seller Value Tech, fulfilled by Walmart): Walmart's specification table listed 256GB storage / 8 cores against 512GB / 6-core Ryzen 5 220 in its title, description, and Dell's official specifications. The inconsistency was disclosed on the card first and the seller was never described as independently vetted; because it was not conclusively resolved, the listing was then removed rather than published with a warning. No replacement was added. A comparable direct-retailer alternative found December 31 was the ASUS V16 V3607VM-WS71-CB at $999.99 sold by Best Buy itself — reported for decision, not added.
- Samsung Odyssey G5 G50F: live price was $349.99 (not the staged $209.99), sale gone, delivery and pickup unavailable for the checked ZIP; removed.
- Fitbit Charge 6 ($99.95): pickup and shipping both unavailable in the checked location; removed.

## Moved / corrected

- Elgato Stream Deck MK.2 moved from Keyboards, Mice & Headsets to Desks, Chairs, Lighting & Setup (streaming/setup device). No other retained product changed category.
- Samsung Galaxy A17 5G price corrected $219.99 → $269.99 (both carrier options) after live recheck.
- Roku Ultra: unverified "(2nd Edition)" and included-cable claims removed from name/description.
- Seller of record and an availability line are now explicit on every card; non-affiliate, price/availability-change, ZIP-variation, and marketplace seller-of-record disclosures are on the page. Draft privacy/terms/contact/buying-standards pages are included as staging drafts only (see blockers).

## Image verification outcomes

- HP Victus 15-fb3023dx / E91LDUA#ABA (Best Buy SKU 6695552): exact Best Buy model image found, visually confirmed, and added; the product is no longer image-less. Retained with a strengthened availability warning (below).
- Third-party-hosted images were visually checked against the exact listed model in the December 31 real-browser pass. Replaced with retailer/manufacturer primaries: Nintendo Switch 2 Pro Controller (Target), Logitech G PRO X SUPERLIGHT 2 White 910-006636 (Logitech G), Roku Ultra 4850R (Best Buy), Govee RGBIC Table Lamp (Target). Ring Battery Doorbell was replaced with a Lowe's primary before its later removal. Sony BRAVIA 7 II, Apple Mac mini M6, Dyson V15, and Shark air purifier images became moot when those products were removed.
- Further exact-model fixes in the full recheck: SteelSeries Arctis Nova 7 Gen 2 primary buy image; DualSense upgraded to the 800px Target asset; AirTag image replaced before its later removal.
- Remaining flagged images: Samsung 990 PRO 2TB image is exact-model but Adorama-hosted, and MINISFORUM NAB6 Lite image is exact-unit but manufacturer-hosted, because B&H image URLs return 403 on standalone fetch and would risk broken cards. iBUYPOWER Trace and CyberPowerPC desktop images show a keyboard/mouse; inclusion in the box was not verified and is not claimed on the cards. Packaging shots remain for the Switch 2 Pro Controller, Govee lamp, and Roku Ultra.
- All remaining image URLs returned HTTP 200 with image content in the December 31 passes. That is a December 31 snapshot, not a fresh check at handoff.

## Price / stock / seller status and January 1 recheck

All 38 products in the intermediate catalog were rechecked live on December 31, 2026, about 3:13–3:19 PM EST (retailer/manufacturer pages in a real browser; Walmart items via product-details, ZIP 29501), and HP Victus again at 3:26 PM EST. The 32 remaining products carry checked date 2026-12-31 from that pass. Prices, stock, and sellers are **not** represented as freshly verified beyond that snapshot.

Unresolved / recheck items:
- HP Victus 15-fb3023dx: $829.99, sold by Best Buy, shipping unavailable, Myrtle Beach pickup not in stock until January 8 at check time. Card carries an availability warning; recheck immediately before any publication and consider holding it if shipping is still unavailable. Best Buy comparable value is not shown as an original price.
- Logitech G PRO X SUPERLIGHT 2: manufacturer page confirmed $139.99 with $159.99 struck through; staging was correct.
- Sale items (AirPods Pro 3, Philips Hue, Razer BlackWidow V4 TKL, Elgato Stream Deck, Logitech, SteelSeries) and every other remaining product need the January 1 recheck after year-end sales end — price, availability, seller, destination link, and image. Availability/shipping are ZIP-dependent.
- Seller wording for Target/Lowe's/Apple/Adorama/B&H/Crutchfield rests on retailer-storefront pages with no third-party seller named at check time. CyberPowerPC main offer was sold by Best Buy, with separate marketplace offers possibly appearing.
- Monitors & Displays is down to 1 product; a verified direct-retailer monitor (and, if wanted, a direct-retailer gaming laptop to replace the Alienware) would strengthen the lineup, but nothing was added without instruction.
- Contact page has no real contact address yet — none was invented; James must supply/approve a contact method, and privacy/terms wording needs review before publication.

## Real-browser QA — INCOMPLETE (unresolved blocker)

Real desktop/mobile visual QA is **not** marked passed. The staging files are unpublished and not publicly hosted, hosting them for a browser pass would be publishing/deploying, and no local browser engine is available in this environment to render the local files. CSS breakpoint inspection, JS syntax/logic checks, DOM-stub loading/failure/retry/empty-state tests, local HTTP serving, and live opening of retailer destinations were done, but none of that is a substitute for rendered layout, overflow, card-image rendering, category/search/combined-filter/budget interaction, and retailer click-through from the rendered page at desktop (~1280–1440px) and mobile (~375–390px) widths. To run it: unzip this package, serve the folder (for example `python3 -m http.server 8000`), and open it in a desktop browser plus mobile device emulation.

## No-live-change confirmation

Only local staging files and this ZIP were created/changed. The live site, deployment, and DNS remain untouched, staging remains unpublished, and publication still requires James's explicit approval.
