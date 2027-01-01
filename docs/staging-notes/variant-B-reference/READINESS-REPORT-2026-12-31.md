# Vyrovant 31-product staging — readiness report (Dec 31, 2026, evening recheck)

Staging only. Nothing published/deployed, no DNS change, no spending, no cart
added, no Under $25 filter (0 verified matches; cheapest $25.88), no sample
products/prices substituted, legal/contact draft banners intact.

## Verdict
Ready for final review. Not ready to publish until James makes the
legal/contact decisions below and gives final publication approval.
The Jan 1 full recheck was completed early on Dec 31 evening; prices/stock
are a Dec 31 snapshot and should be spot-rechecked if publication slips.

## Passed
- Retailer links/facts: 31/31 PASS. All 29 non-Walmart links opened in a real
  browser (6:49–6:54 PM EST): exact product/model, staging price = page price,
  0 price changes, 0 blocked, 0 wrong/404. Both Walmart items verified via
  Walmart catalog for ZIP 29501: VIZIO SV210Y-08 $128.00 in stock, sold by
  Walmart.com; Anker Zolo 10,000mAh $25.88 in stock, sold by Walmart.com.
  This clears the 18 previously blocked/unverified retained links
  (12 Best Buy timeouts + 6 403s) — none failed today.
- Product imagery: retailer photos match named models for 31/31 (caveats
  below). Six category photo tiles render correctly desktop+mobile: clean
  photos, live-text labels, no baked-in duplicate labels, Everyday Tech last.
- Rendered QA (Chromium, local): 1440/1280/390/375 — "31 picks", 31 grid
  cards + 3 featured, 6 tiles, no JS errors, search "controller"=4,
  Under $50=3, Under $100=9, Premium present, cart=0, Under $25 absent.
- Safeguards: non-affiliate disclosure on page + privacy + buying-standards;
  no analytics/cookies/external scripts in staging files; draft banners on
  privacy/terms/contact/buying-standards.

## Fixed in staging today (verified, independently safe)
- 1px horizontal overflow at 1440px: cause was the "Everyday Tech" nav
  button ending at x=1441. Nav button padding 9px→8px at >=1400px plus
  overflow-x:clip on html. Re-rendered: overflow 0px at all four viewports,
  no other visual change. Impact: none on content/prices/links.

## Failed
- Nothing failed. No broken links, no price mismatches, no wrong products.

## Caveats / weaker evidence (exact)
- Best Buy pages did not label the main-offer seller in the headline area and
  pickup/shipping blocks were still loading; stock evidence is "Add to Cart
  shown", not a quoted in-stock line. Cards already say availability varies.
- Target stock is Florence-specific: AirPods Pro 3 "Limited stock", pickup
  unavailable, shipping Jan 6; Hue 2-pack/DualSense pickup unavailable,
  shipping Jan 6; Switch 2 Pro "Only 2 left"; Govee lamp "Only 3 left",
  shipping Jan 5.
- Govee lamp photo/box reads "Govee Smart Table Lamp 2S" while Target title/
  card say "Govee RGBIC Table Lamp" (TCIN 92583304). Kept card name; flag for
  James/ChatGPT, do not rename without confirmation.
- GIGABYTE A16 CMHI2US893SH retailer image alt text wrongly says "RTX 3050";
  photo badges and page/card correctly say RTX 4050. Alt-text only.
- Samsung 990 PRO and iPhone 17e retailer hero photos were slow/partially
  loaded at capture; identity confirmed by model/config/alt text, visual
  photo confirmation weaker for those two. No mismatch seen.
- Local QA screenshots show dark fallback panels for external product photos
  (sandbox cannot load retailer image hosts); retailer-site photos were
  verified in the real browser instead. Cropping on the live page with real
  photos loaded remains to eyeball at final review/preview.
- Monitors & Displays still has 1 product (known thin category, not padded).
- Logitech SUPERLIGHT 2: main photo white (correct); a lower lifestyle image
  on retailer page shows black mouse. Not a staging issue.

## Decisions still needed from James (recommended wording)
1. Contact method: publish TikTok @vyrovantofficial and/or an email address
   James provides (none invented). Recommended wording: "Questions,
   corrections, or a price that looks wrong? Message Vyrovant on TikTok
   @vyrovantofficial. We read every message; replies may take a few days.
   For orders, delivery, and returns, contact the retailer — Vyrovant does
   not sell products directly." (No response-time promise until sustainable.)
2. Business name/address: recommend "Vyrovant" only, no home address published.
3. Privacy: approve draft as-is (hosting logs, no accounts/payment/name
   collection, retailer policies). Confirmed: staging has no analytics,
   cookies, or external scripts — approve stating that, and update the page
   before adding any.
4. Affiliate: approve current wording — links are non-affiliate, no
   commission; if affiliate links are added later they will be disclosed and
   may earn commission at no extra cost to the buyer.
5. Terms: approve draft as-is (prices/availability change, retailer page is
   final, seller of record, Vyrovant not the seller, trademarks). Recommend
   omitting governing-law/liability clauses for now rather than inventing
   legal language; revisit with proper advice if the site grows.
6. Buying standards: approve draft, keep "images matched to the exact model
   where possible" (honest given the two slow-loading photos above).
7. Separately approve removing the four draft banners, then give final
   publication approval. Neither is assumed from this report.

## Additional safe changes identified (not applied without approval)
- None needed for correctness. Optional later: add Under $25 only when a
  verified sub-$25 product exists; add a cart only if Vyrovant ever sells
  directly; strengthen Monitors category with verified picks.
