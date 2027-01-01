# Vyrovant Route 2 rendered QA — December 31, 2026

Staging only. Nothing published, deployed, DNS-changed, or spent. James keeps final publication approval.

## Setup (Route 2, as chosen)
- Installed Playwright (Python venv at ~/workspace/vyrovant/tools/pw-venv) + Chrome Headless Shell 161.0.8219.4 locally. No cost.
- Served the follow-up staging copy locally (127.0.0.1 only, never hosted) and rendered it in real Chromium.
- Viewports: desktop 1440x1000, desktop 1280x900, mobile 390x844, mobile 375x812. Screenshots in qa-screenshots/ (16 PNGs: top/mid per viewport, search + controllers states on 1440/390, privacy/terms/contact/buying-standards on mobile 390). Raw data: qa-results.json.

## Passed (rendered, not static)
- All 4 viewports: 32 product cards render, count reads "32 picks", no horizontal overflow (scrollWidth == innerWidth), hero/nav/pills/category tiles/featured picks render as designed.
- Interactions on desktop 1440 and mobile 390: search "controller" -> 4 picks; Under $100 pill -> 9; Controllers filter -> 4; All -> back to 32.
- Info pages (privacy/terms/contact/buying-standards) render on mobile 390 with no overflow; draft banners still present (unchanged, awaiting James contact/legal approval).
- Product-image fallback works: when an image cannot load, the card shows its category icon instead of a broken-image glyph.

## Defects found in first render and fixed in staging (re-rendered after)
1. Category tile images (cat-*.jpg) were crops of the reference mockup containing baked-in duplicate labels and stray "Featured Gaming Picks" text. Removed; tiles now use clean icon + label. Files deleted from package.
2. Desktop category nav clipped at 1440 ("Desks, Chai..."). Nav now fits fully at >=1400px; below that it scrolls horizontally by design (1280 verified no page overflow after breakpoint correction).
3. Product-art fallback area was stark white; now a dark radial panel matching the theme (loaded product photos still sit on white via the img rule).

## Honest limitations
- External retailer product images could not load inside this sandbox (net::ERR_TUNNEL_CONNECTION_FAILED for every external host; local assets all 200). So screenshots show icon fallbacks, not photos. This is an environment network limit, not evidence the image URLs are broken — the December 31 product audit had all 32 image URLs HTTP 200. Photo appearance/cropping in a real browser remains unverified here.
- Console errors in qa-results.json are exclusively those tunnel failures; no JS/page errors.
- Prices/stock are the December 31 snapshot; January 1, 2027 10:53 AM EST full recheck still stands. 19 retailer links remain blocked/unverified from the follow-up report. Contact method + legal wording still need James's approval. Monitors category still has 1 product.

## Verdict
Rendered desktop/mobile QA: PASSED for layout, responsiveness, search/filters/pills, and fallback behavior at 1440/1280/390/375, with the external-photo caveat above. Not a launch recommendation by itself: Jan 1 recheck, contact/legal approval, and James's final approval still gate publication.
