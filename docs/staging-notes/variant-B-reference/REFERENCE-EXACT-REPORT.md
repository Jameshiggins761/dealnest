# Vyrovant reference-exact staging — Dec 31, 2026
James confirmed the remodel reference picture is correct and wants the remodel to look exactly like it.
Built in staging only from the frozen 31-product package. Nothing published/deployed, no DNS, no spending.

## Matched to reference
- Black neon design, gradient VYROVANT logo, pill search, category nav (Home active)
- Italic gradient "Gaming first. Tech second.", subhead, checks, Start Shopping
- Neon gaming-setup hero image
- Six category tiles now PHOTO tiles (photo regions cropped from James's reference, labels are live text, no baked-in duplicate labels), approved order, Everyday Tech last/supporting
- Featured Gaming Picks, trust bar, footer "Level Up Your Setup. Shop Smarter."
- All-picks grid, search/category/budget filters, disclosures, draft legal/contact banners intact

## Honest differences (safety, not oversight)
- NO Cart (0): Vyrovant has no cart/checkout; a fake cart would mislead shoppers.
- NO Under $25 pill: cheapest verified product is $25.88, so Under $25 matches 0 products. Under $50 (3), Under $100 (9), Premium remain. Add Under $25 only when a verified product under $25 exists.
- Featured picks are VERIFIED catalog products, not the reference's sample products/prices:
  Budget 8BitDo Ultimate 2C $29.99; Midrange SteelSeries Arctis Nova 7 Gen 2 $149.99; Premium HyperX OMEN 27 OLED $499.99.
  Reference samples (HyperX Cloud III $79.99 / SteelSeries Apex 5 $109.99 / ASUS ROG Swift OLED $799.99) were NOT used — unverified.

## QA (Playwright/Chromium, localhost)
- 1440/1280/390/375: 31 cards, "31 picks", 3 featured, 6 photo tiles, no JS errors
- Search "controller"=4, Under $50=3, Under $100=9
- Overflow: 0px except 1px at 1440 (pre-existing)
- 8 screenshots in qa-screenshots/
- Caveat: external retailer product photos can't load in this sandbox (tunnel failures), screenshots show dark fallback panels; Dec 31 audit had image URLs HTTP 200. Real-browser photo cropping still unverified.

## Gates before publish
Jan 1 10:53 AM EST full recheck; contact/legal approval; ChatGPT review; James final publication approval.
