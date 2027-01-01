# Vyrovant frozen staging package — reconciliation (December 31, 2026)

Staging only. Nothing published, deployed, DNS-changed, or spent. James retains
final launch approval. **Not launch-ready**: the January 1, 2027 10:53 AM EST
full product recheck, the external-image visual check, and James's
legal/contact decisions below still gate publication.

This document is the controlling record for catalog count and package contents.
Earlier reports in this package (CONSOLIDATED, MIDNIGHT, FOLLOWUP,
PRODUCT-AUDIT, ROUTE2-QA) are historical: where they say 32 products, retain
the HP Victus, or describe rendered QA as not passed, this reconciliation and
the frozen re-render supersede them.

## Frozen source of truth

`preview-frozen-2026-12-31/` (ZIP: `vyrovant-frozen-staging-2026-12-31.zip`):
Route 2 `index.html` with its three staging fixes (category tiles use clean
icon + label, desktop nav fits at >=1400px, dark product-art fallback panel),
`products.json` (31 products), `hero-setup.jpg`, the four draft info pages with
banners intact, all reports, Route 2 screenshots/results, and the frozen
re-render screenshots/results (`qa-screenshots-frozen/`,
`qa-results-frozen.json`). `hero-reference.jpg` and the removed `cat-*.jpg`
tiles are excluded.

## 31-versus-32 discrepancy — resolved at 31

The only differing item is the **HP Victus 15.6-inch Gaming Laptop — Mica
Silver (model 15-fb3023dx / E91LDUA#ABA, $829.99, Best Buy, Gaming PCs &
Laptops)**. The 32-product branch retained it with an availability warning.
The December 31 afternoon recheck confirmed shipping unavailable to ZIP 29501
and Myrtle Beach pickup not in stock until January 8 — the same
shipping-and-pickup-unavailable standard that removed the Fitbit Charge 6 and
Samsung Odyssey G5. The frozen catalog therefore excludes it. No replacement
was added; the ASUS V16 V3607VM-WS71-CB ($999.99, Best Buy) remains a decision
item only and may be proposed after January 1 only if actually confirmed then.

Two verified December 31 corrections from the 31-product branch are merged in:
the Apple iPhone 17e link now goes to the exact buy page (not the accessories
attach step), and the Samsung 990 PRO 2TB card carries its verified $609.99
original price beside $379.99.

Counts now agree everywhere in the frozen package:
- Total: **31 picks** (rendered count confirmed, see QA addendum)
- Gaming PCs & Laptops 5 / Monitors & Displays 1 / Keyboards, Mice & Headsets
  4 / Controllers & Console Gaming 4 / Desks, Chairs, Lighting & Setup 3 /
  Everyday Tech 14
- Budget 9 / Midrange 10 / Premium 12; pills Under $50 = 3, Under $100 = 9,
  Premium = 12

## Frozen re-render QA addendum

Re-rendered locally in Chromium (127.0.0.1 only) after freezing, at 1440x1000,
1280x900, 390x844, 375x812: 31 cards and "31 picks" at every viewport; search
"controller" = 4, Under $100 = 9, Controllers filter = 4 (desktop 1440 and
mobile 390); no page errors; info pages render at 390 with draft banners and
no horizontal overflow (scrollWidth == innerWidth; desktop 1440 shows the same
1px scrollWidth difference, 1441 vs 1440, present in the Route 2 raw data).

**External-image limitation preserved:** external retailer product images
still cannot load inside this sandbox (tunnel failures), so screenshots show
the category-icon fallback, not photos. That is an environment limit, not
evidence the image URLs are broken, and no product image was replaced with a
guessed asset. Exact-model photo appearance/cropping in a real browser remains
an explicit unresolved visual check for the January 1 recheck (verify through
a permitted route or local cache and document source/evidence, or leave it
unresolved — do not guess).

## 19 blocked/unverified retailer links — per-item status

Status is the controlling December 31 follow-up/Route 2 record. None is
labelled broken (no 404/410 evidence). A parallel December 31 recheck report
claimed real-browser openings; where records conflict the stricter status is
kept, and January 1 must re-verify every retained item in a real browser
regardless — December 31 status is not January 1 verification.

Confirmed unavailable (1):
- HP Victus 15-fb3023dx (Best Buy) — shipping unavailable, pickup not until
  January 8 at check time; removed from the frozen catalog (above).

Blocked/unverified — Best Buy timeouts (12 retained):
Logitech G321; ROG Xbox Ally X; 8BitDo Ultimate 2C; HyperX OMEN 27 OLED;
Samsung Galaxy A17 5G; Google Pixel 10a; TCL 55Q6LR; Anker Prime Foldable
Charger 100W; SanDisk Portable SSD 1TB; Apple MacBook Air M5; GIGABYTE GAMING
A16 CMHI2US893SH; iBUYPOWER Trace.

Blocked/unverified — 403s (6 retained):
Razer BlackWidow V4 TKL (Newegg); GIGABYTE GAMING A16 EVHS3US894SH (Newegg);
MINISFORUM NAB6 Lite (B&H); Samsung 990 PRO 2TB (B&H); Elgato Stream Deck
MK.2 (Adorama); Sonos Era 100 (Crutchfield).

Verified among the 19: none carried forward as verified. Confirmed
broken/unavailable links: none — only the HP Victus availability failure.

## Legal/contact decisions needed from James (one list)

Draft banners stay on privacy/terms/contact/buying-standards until James
decides all of the following and gives final launch approval:
1. Contact method to publish (email address, form, or social handle), who
   monitors it, and any response-time wording; approve replacing "Contact
   details are being set up."
2. Whether any business name/address is published on the legal/contact pages,
   or omitted — nothing will be invented.
3. Privacy wording: hosting-provider technical logs, no accounts/payment/name
   collection, retailer privacy policies, and confirm analytics/cookies are
   absent (or disclose them if added).
4. Affiliate wording: confirm links are currently non-affiliate with no
   commission, and approve the future-affiliate disclosure trigger wording on
   privacy and buying-standards.
5. Terms wording: price/availability can change, retailer page is final,
   third-party seller of record, Vyrovant is not the seller, trademark/content
   clause, and whether to add governing-law/liability clauses or omit them.
6. Buying-standards wording: checked-date, verified-prices-only, availability
   and marketplace-seller wording, and "images matched to the exact model
   where possible" (keep that qualifier or strengthen it).
7. Explicit approval to remove the four draft banners, separate from final
   launch approval.

## Remaining gates

1. January 1, 2027 10:53 AM EST full recheck of all 31 retained products:
   exact model, seller, price, stock/availability, retailer destination, and
   exact-model image. Blocked items are marked unverified, never guessed; a
   replacement is proposed only if actually confirmed.
2. External-image visual check (above).
3. James's legal/contact decisions (above) and final launch approval.
4. Monitors & Displays still has only 1 product (known thin category, not
   padded).
