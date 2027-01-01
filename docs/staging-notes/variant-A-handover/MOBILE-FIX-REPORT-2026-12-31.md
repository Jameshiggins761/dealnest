# Vyrovant reference-exact staging — mobile-only refinements (Dec 31, 2026)

Staging only (`preview-reference-exact-mobile-fix-2026-12-31`, copied from
`preview-reference-exact-2026-12-31`). Nothing published or deployed, no DNS
changes, no banners removed, no costs. Product data, verified prices, links,
disclosures, and legal/contact pages are byte-identical to the reference-exact
staging (`products.json`, `privacy.html`, `terms.html`, `contact.html`,
`buying-standards.html` verified identical). The only file changed is
`index.html`, and only for the two requested mobile issues.

## 1. Mobile navigation (375px and 390px)
The category nav is now a deliberate horizontally scrollable nav on mobile:
- A cyan chevron (›) scroll cue with a fade overlays the right edge, so no
  category label or icon is hard-clipped at the edge. In the fresh top
  screenshots, "Home" and "Gaming PCs & Laptops" are fully visible and the
  chevron shows more categories are a swipe away.
- Scroll-snap, touch momentum scrolling, and 52px end padding, so the last
  category ("Everyday Tech") scrolls fully clear of the chevron cue.
- Verified programmatically at 375px and 390px: all 7 categories
  (Home, Gaming PCs & Laptops, Monitors & Displays, Keyboards/Mice/Headsets,
  Controllers & Console Gaming, Desks/Chairs/Lighting/Setup, Everyday Tech)
  can be scrolled fully into view, clear of the cue zone.

## 2. Hero trust-point row
"Affordable Picks", "Honest Reviews", and "No Filler" now wrap as whole
items (each wrapped in a nowrap span, mobile line-height loosened):
- 375px: balanced two lines — "✓ Affordable Picks  ✓ Honest Reviews" /
  "✓ No Filler". "Filler" is no longer stranded on its own line.
- 390px: all three fit cleanly on one line.

## Checks (Chromium/Playwright, localhost)
- Horizontal overflow: 0px at 375px and 390px (document and body), and 0px
  at desktop 1280px/1440px. No JS errors at any width.
- 31 product cards, 3 featured, 6 category tiles, "31 picks" at every width
  — product data unchanged.
- Desktop unchanged: all new CSS sits inside the `max-width:760px` mobile
  layer (plus a `display:contents` nav wrapper and the trust-point spans,
  which do not alter desktop layout). Fresh desktop top screenshots at
  1280px and 1440px are pixel-identical to the reference-exact staging
  screenshots (0 differing pixels).
- Fresh actual screenshots attached: mobile-375 top/mid, mobile-390 top/mid
  (also in `qa-screenshots/`, with `qa-results.json`).

## Gate
Staging only for James's review. Do not publish or deploy without his
explicit approval.
