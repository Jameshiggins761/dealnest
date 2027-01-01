# Vyrovant staging audit v2

Review-only. Restructured from `AUDIT.md`; no project files were changed. All items apply to Variant A, Variant B and the Govee base unless stated otherwise.

## 0. Owner approvals needed (not defects)

- **Publication.** James has not given final approval to publish (HANDOVER.md §5). Fix: Get James's explicit approval before any publish step.
- **Draft-banner removal.** Removing the four "Staging draft for review — not published" banners needs separate approval. Fix: Get James's approval separately, and keep the banners until then.
- **Six legal/contact wording changes.** James has not personally confirmed the six recommendations. Fix: Get his personal confirmation of each change before applying it.
- **Final legal wording.** Privacy, Terms, Contact and Buying Standards are still drafts, and Terms intentionally omits governing-law and liability clauses. Fix: Get James's personal approval of the wording, and consider professional advice on Terms.
- **Navigation choice.** Neither Variant A nor Variant B is approved for the 1280px navigation. Fix: Have James and Gabriella choose one, leaving the other and the base untouched until then.
- **Image rights.** Image-use rights and affiliate image feeds are not secured for the 31 hotlinked product photos (HANDOVER.md §5.5). Fix: Get James's decision on using images under retailer or affiliate terms, or self-hosting them with permission.
- **Stream Deck category.** The catalog puts the Elgato Stream Deck in "Desks, Chairs, Lighting & Setup" (a deliberate move, per CONSOLIDATED-REPORT.md), but HANDOVER.md §8 says it stays in Keyboards/Mice/Headsets. Fix: Ask James which category he wants and align the catalog or the rule.
- **"Honest Reviews" wording.** The hero checklist says "Honest Reviews", but the site publishes no reviews. Fix: Ask James whether to keep it or use supported wording such as "Honest Picks", preserving the approved 1440px look.
- **Mobile layout.** The current builds stack featured cards and trust items and wrap the filters. HANDOVER.md §4 and the older screenshots describe a swipe carousel, a 2x2 trust bar and swipeable filters. Fix: Confirm with James that the current layout is intended, and correct HANDOVER.md if so.
- **Product corrections.** Any changes from the Jan 1 recheck need review first. Fix: Report discrepancies and update the catalog only after approval.

## 1. Product accuracy and retailer verification

- **[High] Product data is a Dec 31 snapshot.** Every card shows "Checked: Dec 31, 2026", and year-end sales ended that night, especially affecting the eight cards with sale prices. Fix: Finish the Jan 1 recheck of price, stock, seller, link, image and disclosures, and report discrepancies before changing anything.
- **[Low] Older notes disagree on the live catalog count.** Some catalog notes say "live 77"; HANDOVER.md and `products-live-76.json` say 76. Fix: Treat 76 as current and ignore the older figure.

## 2. Shopping functionality and broken links

- **[Medium] No fallback without JavaScript.** There is no `<noscript>` message, so visitors without JavaScript see "Loading picks…" forever. Fix: Add a short `<noscript>` note explaining that picks need JavaScript.
- **[Low] Tracking parameters on the VIZIO link.** The Walmart link carries unnecessary non-affiliate parameters `?classType=REGULAR&athbdg=L1103`. Fix: Trim the URL to the plain product path and confirm it still opens the same item.
- **[Low] Opaque Target link.** The Switch 2 Pro Controller link `target.com/p/-/A-94704613` has no product slug; it works and the page title matches. Fix: Optionally replace it with the full slugged URL.
- **[Low] Misleading AirPods URL slug.** The AirPods Pro 3 slug reads `ap2022-true-wireless-bluetooth-headphones`, but the page title is "Apple AirPods Pro 3…". Fix: No change needed unless Target redirects it; recheck it on Jan 1.

Verification gap, not a confirmed defect: **UNVERIFIED — MANUAL CHECK REQUIRED** for Best Buy, Newegg, B&H, Adorama and Crutchfield. These retailers blocked or timed out automated requests. Their links are not known to be broken. Fix: Have James open these links manually.

## 3. Mobile and desktop layout problems

- **[High] Govee base clips the navigation at 1280px.** "Desks, Chai…" is cut off and there is no scroll cue. Variant A shows all seven categories and Variant B adds a scrolling chevron; all three builds rendered identically at 1440px and on mobile at 390/375px. Fix: Once James and Gabriella choose A or B, implement only that variant, and never deploy the Govee base as-is.

## 4. Image rights and image reliability

- **[High] Hotlinked images are heavy and fragile.** The 31 product images total about 2.7 MB (iPhone 17e 581 KB, MINISFORUM 366 KB, Logitech 356 KB, SanDisk 258 KB), send visitor requests to third-party hosts, and fail if a retailer moves a file. Fix: Where James's image-rights decision allows, self-host resized WebP copies (about 600px wide) and keep the emoji fallback.
- **[Medium] Cross-retailer image hosts.** The Samsung 990 PRO and MINISFORUM NAB6 Lite are sold by B&H but use images from `www.adorama.com` and `cdn.shopify.com`; both load and show the right product, but could fail or draw complaints. Fix: Switch both to permitted B&H or manufacturer images of the exact model.
- **[Medium] Non-featured photo appearance unverified.** Real-browser cropping is unverified for the 28 non-featured cards, and earlier QA screenshots showed fallback panels. Fix: Do a real-browser visual pass of all 31 cards at 1440, 1280 and 390px.
- **[Low] Fallback emoji icons don't match products.** 🎮 appears for the Stream Deck, Logitech mouse, SteelSeries headset and Samsung 990 PRO, 📺 for the Sonos speaker, and 🏠 for the Govee lamp versus 💡 for Hue bulbs. Fix: Set each `icon` to match the product type.
- **[Low] Logitech mouse image has a black background.** The white SUPERLIGHT 2 on black differs from the other white-background photos. Fix: Use a permitted white-background image of the same white model.

## 5. Legal, privacy and accessibility

- **[High] Internal reports and scripts sit with the site files.** Each staging folder contains 13 markdown reports, QA JSON, QA screenshots and Python QA scripts, so pushing a whole folder to `main` would publish them. Fix: Deploy only `index.html`, `products.json`, the four info pages, `hero-setup.jpg`, `tiles/`, and the chosen variant's `CNAME`.
- **[Medium] Struck-through original prices lack a screen-reader label.** Eight cards show an `originalPrice` (for example SteelSeries $199.99 next to $149.99) with no "was" label for screen readers. Fix: Add visually hidden "Was" text before each original price.
- **[Medium] Privacy page doesn't mention TikTok.** `contact.html` sends visitors to TikTok, but `privacy.html` only covers hosting logs and retailer sites. Fix: After James approves the wording, add a sentence that TikTok messages are handled under TikTok's privacy policy.
- **[Low] Contact link lacks `noreferrer`.** The TikTok link in `contact.html` uses `rel="noopener"`, while product links also use `noreferrer`. Fix: Change it to `rel="noopener noreferrer"`.

## 6. SEO and remaining polish

- **[Medium] SEO basics missing.** No page has a canonical URL, Open Graph or Twitter tags, `robots.txt` or a sitemap, and product content is rendered by JavaScript from `products.json`. Fix: Add canonical and social meta tags plus `robots.txt` and `sitemap.xml` at launch, after the domain is final.
- **[Low] Catalog imbalance.** Monitors & Displays has 1 product and Everyday Tech has 14 of 31. Fix: After launch, add 2–3 verified monitors; never pad with unverified products.
- **[Low] Info pages link only back to home.** Privacy, Terms, Contact and Buying Standards don't link to each other. Fix: Optionally add the same footer links used on the homepage.

## Counts

- **Technical defects: 19** — Critical 0 · High 4 · Medium 6 · Low 9
- **Separate, not counted above:** 10 owner approval items in Section 0, and 1 unverified retailer-link item (Best Buy, Newegg, B&H, Adorama, Crutchfield: UNVERIFIED — MANUAL CHECK REQUIRED).
