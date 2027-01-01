# Vyrovant follow-up staging report — December 31, 2026

Staging only. Nothing published, deployed, DNS-changed, or spent. No launch recommendation: rendered QA and link blockers below remain, and James keeps final approval.

## 1. QA contradiction reconciled
Two different things were conflated in wording, not in fact:
- Retailer-page checks (real browser): the 38 products in the intermediate catalog had their retailer/manufacturer pages opened live on December 31, 2026, about 3:13–3:19 PM EST (Walmart items via product-details, ZIP 29501; HP Victus again 3:26 PM EST). That is product/price/seller verification, not site QA. No device/viewport was recorded for that pass and no screenshots from it exist in the package.
- Rendered staging-site QA: NOT PASSED. The local Chromium refuses to start in this environment, no other browser engine is available, and hosting the files to test them would be publishing. Static checks only: JS syntax, filter-logic counts against the data, CSS breakpoint inspection, DOM-stub states, local HTTP 200 for index.html/products.json. None of that is rendered desktop (~1280–1440px) or mobile (~375–390px) QA, and it is not described as such. No QA screenshots exist to provide.
- Correction going forward: "rechecked in a real browser" refers only to retailer destinations; the staging page itself has never been rendered and reviewed.

## 2. AirPods Pro 3 / Target URL — resolved, card kept
Opened the actual destination in a real browser December 31, 2026 (~4:54 PM EST): https://www.target.com/p/ap2022-true-wireless-bluetooth-headphones/-/A-85978609
Despite the 2022-era slug, the page is "Apple AirPods Pro 3 Wireless Earbuds with Active Noise Cancellation," $199.99 (reg $249.99), specs "Product Model: Apple AirPods Pro 3," TCIN 85978609, street date September 19, 2025. Name, price, and original price on the card match the destination. No change needed; not a guess.

## 3. Flagged model/spec claims — all verified December 31, 2026
- VIZIO SV210Y-08 (Walmart, ZIP 29501): $128.00, sold by Walmart.com, in stock. Listing description and specifications both state "Soundbar remote control sold separately." Card claim is correct; kept as-is.
- Roku Ultra (Best Buy, opened in real browser): model 4850R, 2024 series, $149.99, sold by Best Buy. Card updated to say "Model 4850R (2024)"; no "2nd Edition" claim on the card.
- Nintendo Switch 2 Pro Controller (Target, opened in real browser): $89.99, GL/GR buttons and C Button confirmed on the page, no model number shown (TCIN 94704613). Card wording corrected from "Model Target A-94704613" to "Target item A-94704613."
- ASUS TUF F16 (Best Buy, opened in real browser): exact model FX608JMI-TF/F16_76 as listed (the string is real, not garbled), i7-14650HX, RTX 5060, 16GB DDR5, 512GB SSD, $1,389.99, sold by Best Buy. Spelling corrected to "Jaeger Gray."
- CyberPowerPC GMA6000BSTV6 (Best Buy, opened in real browser): GPU is AMD Radeon RX 9060 8GB — not RX 9060 XT — Ryzen 7 8700F, 16GB DDR5, 1TB SSD, $1,309.99, sold by Best Buy. Card was correct; kept.
No material mismatch found, so no hold/remove among these five.

## 4. Under $25 pill — removed
The pill returned 0 products (cheapest item $25.88). It is removed from index.html; no products were added. Remaining pills and counts agree with the filter logic (price < cap; Premium = $300+): Under $50 = 3, Under $100 = 9, Premium = 13. (Under $30 was rejected as a replacement: it returns the same 3 products as Under $50.)

## 5. Legal/contact pages — still drafts
privacy.html, terms.html, contact.html, and buying-standards.html all still carry the "Staging draft for review — not published" banner. No contact address was invented; the contact page still says details are being set up. James must approve contact details and legal wording before banners come off.

## 6. Retailer links — blocked/unverified, with three now opened
The audit's 22 blocked links (16 Best Buy timeouts + 6 403s) were and remain "blocked/unverified" — not broken (no 404/410 anywhere), not verified. Update from this follow-up: three of the 16 Best Buy links (Roku Ultra, ASUS TUF F16, CyberPowerPC) were opened successfully in a real browser on December 31, 2026, so 19 links remain blocked/unverified: 13 Best Buy timeouts (logitech-g321, rog-xbox-ally-x, 8bitdo-ultimate-2c, hyperx-omen-27-oled, samsung-galaxy-a17-5g, google-pixel-10a, tcl-55q6lr, anker-prime-foldable-charger-100w, sandisk-portable-ssd-1tb, hp-victus, apple-macbook-air-m5, gigabyte-gaming-a16-cmhi2us893sh, ibuypower-trace) and 6 403s (razer-blackwidow-v4-tkl and gigabyte-gaming-a16-evhs3us894sh on Newegg; minisforum-nab6-lite and samsung-990-pro-2tb on B&H; elgato-stream-deck-mk-2 on Adorama; sonos-era-100 on Crutchfield). No claim is made that they all work.

## 7. January 1 recheck — still scheduled
The full-catalog recheck remains scheduled for January 1, 2027, 10:53 AM EST (all 32 products: price, stock, seller, model, link, image), with the two subset jobs the same morning. Its source of truth is updated to this follow-up package. The refreshed report/package will be sent after it runs. Nothing will be published, deployed, DNS-changed, or spent.

## Still blocked, plainly
- Rendered desktop/mobile QA of the staging page: not passed, no screenshots; needs a local serve + real browser/device emulation, or James-approved preview hosting.
- 19 retailer links blocked/unverified (above); prices/stock/sellers are a December 31 snapshot until the January 1 recheck.
- HP Victus availability warning (shipping unavailable, pickup January 8 at check time) goes stale January 8.
- Contact method and legal wording await James's approval; draft banners stay.
- Monitors & Displays still has only 1 product.

Catalog unchanged at 32 products (Gaming PCs & Laptops 6, Monitors & Displays 1, Keyboards/Mice/Headsets 4, Controllers & Console Gaming 4, Desks/Chairs/Lighting/Setup 3, Everyday Tech 14; Budget 9 / Midrange 10 / Premium 13). Changes in this package vs midnight: Under $25 pill removed; Roku/Nintendo/ASUS description wording corrected as noted; this report added.
