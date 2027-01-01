# Vyrovant staging product audit — preview-midnight-2026-12-31

- Catalog audited: `products.json` (32 products, all `checked: 2026-12-31`)
- Audit date: 2026-12-31 (America/New_York)
- Scope: read-only. `products.json` and `index.html` were not edited; nothing published, deployed, or purchased.
- HTTP method: HEAD for every product link and image URL (64 URLs), modest concurrency (6 workers), 15s timeout, at most 1 retry. On HEAD 400/403/405/501, one fallback GET with `Range: bytes=0-1023`. Retailer 403/timeout results are recorded as blocked/unverified, not broken — no 404/410 was observed anywhere.

## Summary counts

| Check | Result |
|---|---|
| Products | 32 |
| Duplicate ids / names / links / images | 0 / 0 / 0 / 0 |
| Missing required fields (id, category, icon, name, label, price, description, retailer, checked, link, linkText, image, seller, availability) | 0 — all 14 fields present and non-empty on all 32 |
| Tier label vs price (Budget <100, Midrange 100–299.99, Premium ≥300) | 32/32 correct (9 Budget, 10 Midrange, 13 Premium) |
| `originalPrice` sanity | 7 present, all greater than `price`; implied discounts 12.5%–44.4% |
| `checked` dates | 32/32 = 2026-12-31 (none stale, none future-dated vs audit date) |
| Seller field | 32/32 present |
| Availability field | 32/32 present (31 generic ZIP-variation line, 1 specific warning — HP Victus) |
| Disclosure | No per-product disclosure field in `products.json`; site-level disclosure present in `index.html` (links are direct/non-affiliate, prices/sellers/availability can change, ZIP variation, marketplace seller-of-record warning, future affiliate disclosure promise). Same non-affiliate statement on privacy/buying-standards pages. |
| Product links HTTP | 10× 200, 6× 403 bot-blocked, 16× timeout (all Best Buy), 0× 404/410 |
| Image URLs HTTP | 32/32 × 200 with image content types |
| Categories | Everyday Tech 14, Gaming PCs & Laptops 6, Keyboards/Mice/Headsets 4, Controllers & Console Gaming 4, Desks/Chairs/Lighting/Setup 3, Monitors & Displays 1 |
| Retailers | Best Buy 16, Target 5, Newegg 2, B&H Photo 2, Walmart 2, Adorama/Logitech G/SteelSeries/Apple/Crutchfield 1 each |

## Blockers / must-verify before publishing

1. **All 16 Best Buy product links timed out** on HEAD (15s, retried once): logitech-g321, rog-xbox-ally-x, 8bitdo-ultimate-2c, hyperx-omen-27-oled, samsung-galaxy-a17-5g, google-pixel-10a, tcl-55q6lr, anker-prime-foldable-charger-100w, sandisk-portable-ssd-1tb, hp-victus-15-6-inch-gaming-laptop-mica-silver, apple-macbook-air-13-inch-m5-16gb-512gb-midnight, roku-ultra-4k-streaming-player-with-voice-remote-pro-2nd-edition-black, gigabyte-gaming-a16-cmhi2us893sh, asus-tuf-f16-fx608jmi-gaming-laptop, ibuypower-trace-tbi5n5601-gaming-desktop, cyberpowerpc-gma6000bstv6-gaming-desktop. This pattern (every Best Buy page, while all 16 Best Buy images on pisces.bbystatic.com returned 200) reads as bot/slow-response blocking of automated checks, not 16 dead links — but it means link liveness, price, seller, and availability for half the catalog could not be re-verified by this audit. Verify in a real browser before publishing; do not treat as broken.
2. **6 product links returned 403** (HEAD and fallback GET where attempted) — blocked-not-broken, same browser-verify caveat: razer-blackwidow-v4-tkl (Newegg), minisforum-nab6-lite (B&H), samsung-990-pro-2tb-internal-ssd-pcie-gen-4x4-nvme (B&H, 403 on retry), elgato-stream-deck-mk-2-black (Adorama), sonos-era-100-wireless-speaker-black (Crutchfield), gigabyte-gaming-a16-evhs3us894sh (Newegg, HEAD 403 then GET connection closed). Their images all returned 200.
3. **apple-airpods-pro-3 name/link mismatch risk:** name says "AirPods Pro 3", but the Target link slug is `ap2022-true-wireless-bluetooth-headphones` (A-85978609) — a 2022-model slug, which predates any "Pro 3". Description gives no model number to resolve it. Verify the Target page is actually the Pro 3 at $199.99 (originalPrice $249.99) before publishing; if the link is the older model, name/price/originalPrice are all wrong for it.
4. **HP Victus availability warning is time-boxed:** description and availability both warn shipping was unavailable and Myrtle Beach pickup was out of stock until January 8 (checked 2026-12-31). Correct and commendably explicit now, but it goes stale on/after Jan 8 — re-check or pull the card then; do not let the dated warning (or the $829.99 price) ride past that date unverified.

## Data audit detail

- **Duplicates:** none by id, name, link, or image. Near-duplicates are legitimately distinct: two GIGABYTE GAMING A16 variants (CMHI2US893SH / EVHS3US894SH, different CPU/GPU/retailer/price) and two Anker chargers/power bank.
- **Tier boundaries handled correctly:** Razer BlackWidow V4 TKL $99.99 = Budget; TCL 55Q6LR $299.99 = Midrange. No label/price mismatches.
- **`originalPrice` (7):** razer-blackwidow-v4-tkl $99.99/$179.99 (44.4% off — largest; verify Newegg was-price), apple-airpods-pro-3 $199.99/$249.99 (20.0%), philips-hue-essentials-a19-2pack $29.99/$37.49 (20.0%), elgato-stream-deck-mk-2-black $119.99/$149.99 (20.0%), logitech-g-pro-x-superlight-2 $139.99/$159.99 (12.5%), steelseries-arctis-nova-7-gen-2 $149.99/$199.99 (25.0%), gigabyte-gaming-a16-evhs3us894sh $1,499.99/$1,799.99 (16.7%). All sane (original > price, no >50% claims). Caveat: the data does not record whether each originalPrice is MSRP or the retailer's own was-price — keep the on-page wording from implying a verified sale saving beyond what the retailer showed.
- **Seller wording:** explicit sold-by on Best Buy/Newegg/manufacturer-direct (Logitech G, SteelSeries, Apple) cards. Weaker "no third-party/marketplace seller named when checked" on Target (5), B&H (2), Adorama, Crutchfield cards — honest, but it is an absence-of-evidence claim; the site disclosure's seller-of-record warning covers it. Walmart cards say seller "Walmart.com" (vs retailer "Walmart") — confirm neither Walmart listing is a marketplace seller (vizio-sv210y-08, anker-zolo-power-bank-10000); both links returned 200 but this audit did not parse page content. CyberPowerPC card correctly flags separate Best Buy marketplace offers.
- **Availability:** uniform generic line on 31 cards; only HP Victus has a specific warning. No card claims in-stock/ships-free — good, nothing to walk back.
- **Link hygiene:** no affiliate parameters observed. Minor: Walmart VIZIO link carries `classType`/`athbdg` params; Apple iPhone 17e link is a configurator URL ending `step=attach`, which may land shoppers on an accessories/attach step rather than the product page — consider the plain buy page. SteelSeries color/platform params are intentional variant selectors. Nintendo Switch 2 Pro Controller link is slugless (`/p/-/A-94704613`) — works (200) but fragile/opaque.
- **Image provenance mismatches (all load, 200):** samsung-990-pro image is hotlinked from Adorama (`www.adorama.com`) while the retailer/link is B&H; minisforum-nab6-lite image is on `cdn.shopify.com` (not B&H). Cross-retailer hotlinks can break or draw complaints; prefer retailer/manufacturer-hosted images matching the listing. All other image hosts match their retailer/manufacturer.
- **Cosmetic:** icon mismatches — 🎮 on Stream Deck, Logitech mouse, SteelSeries headset, Samsung 990 PRO SSD; 📺 on Sonos Era 100 speaker; 🏠 on Govee lamp vs 💡 on Hue bulbs. Category placement is defensible but loose (MacBook Air, MINISFORUM mini PC, Samsung SSD, TCL TV all "Everyday Tech"). `originalPrice` field position varies in JSON (cosmetic only).

## Name/description claim flags (not independently verified — HEAD-only audit)

Internal consistency was checked against link slugs; page content was not parsed, and Best Buy/Newegg/B&H/Adorama/Crutchfield pages were blocked or timed out, so spec claims below rest on the 2026-12-31 check recorded in the data.

- **apple-airpods-pro-3** — see blocker 3 (2022 slug vs "Pro 3" name; no model in description).
- **vizio-sv210y-08** — "Remote control sold separately" is an unusual claim for a soundbar; if wrong in either direction it misleads. Also name/model SV210Y-08 vs link slug SV210Y-0808. Verify included accessories on the Walmart page.
- **rog-xbox-ally-x** — "includes 3 months of Xbox Game Pass Premium" is corroborated by the Best Buy link slug itself; keep, but bundle inclusions change — re-verify with the Best Buy browser check.
- **roku-ultra-...-2nd-edition-black** — id says "2nd edition", name omits it, link slug says 2024 model 4850R. Confirm the edition naming matches the listing so the card doesn't imply a newer revision.
- **nintendo-switch-2-pro-controller-black** — description "Model Target A-94704613" mislabels a retailer TCIN as the model; GL/GR + C Button claims should be confirmed against the listing (link returned 200).
- **gigabyte-gaming-a16 (both variants)** — names are bare model codes with no plain-English descriptor (specs only in description); shoppers scanning names won't know these are laptops. UX flag, not accuracy.
- **cyberpowerpc-gma6000bstv6** — "AMD Radeon RX 9060 8GB" matches the link slug; confirm it isn't an RX 9060 XT listing mis-copied (price/specs differ).
- **asus-tuf-f16-fx608jmi** — model string "FX608JMI-TF/F16_76" looks garbled; verify exact model number.
- **Newer-model claims resting solely on the Dec 31 check** (no internal contradiction found; Apple link returned 200): iPhone 17e specs (A19, 48MP, Ceramic Shield 2, MagSafe), Pixel 10a, MacBook Air M5, Galaxy A17 5G (incl. the both-activation-options $269.99 note), TCL Q6LR "2026" in slug, HyperX OMEN 27 OLED, SteelSeries Arctis Nova 7 Gen 2, Logitech G321. This audit cannot confirm these specs/prices from HEAD responses.
- No description claims free shipping, in-stock status, warranties, or included accessories beyond the ROG Game Pass bundle and the VIZIO remote note above. No invented-looking discount percentages are stated in text.

## HTTP results per product

Link status shows final host after redirects; "timeout" = no response within 15s on either attempt (blocked/unverified, not broken); 403 = retailer bot-block (blocked-not-broken).

| id | retailer | price / label | link | image |
|---|---|---|---|---|
| logitech-g321 | Best Buy | $59.99 / Budget | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| rog-xbox-ally-x | Best Buy | $999.99 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| 8bitdo-ultimate-2c | Best Buy | $29.99 / Budget | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| razer-blackwidow-v4-tkl | Newegg | $99.99 / Budget | HEAD 403 -> GET 403 (www.newegg.com) | 200 (c1.neweggimages.com) |
| hyperx-omen-27-oled | Best Buy | $499.99 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| minisforum-nab6-lite | B&H Photo | $639.00 / Premium | HEAD 403 -> GET 403 (www.bhphotovideo.com) | 200 (cdn.shopify.com) |
| samsung-galaxy-a17-5g | Best Buy | $269.99 / Midrange | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| google-pixel-10a | Best Buy | $599.00 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| vizio-sv210y-08 | Walmart | $128.00 / Midrange | 200 (www.walmart.com) | 200 (i5.walmartimages.com) |
| tcl-55q6lr | Best Buy | $299.99 / Midrange | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| apple-airpods-pro-3 | Target | $199.99 / Midrange | 200 (www.target.com) | 200 (target.scene7.com) |
| philips-hue-essentials-a19-2pack | Target | $29.99 / Budget | 200 (www.target.com) | 200 (target.scene7.com) |
| anker-zolo-power-bank-10000 | Walmart | $25.88 / Budget | 200 (www.walmart.com) | 200 (i5.walmartimages.com) |
| anker-prime-foldable-charger-100w | Best Buy | $69.99 / Budget | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| sandisk-portable-ssd-1tb | Best Buy | $159.99 / Midrange | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| sony-dualsense-wireless-controller-for-playstation-5-white-black | Target | $74.99 / Budget | 200 (www.target.com) | 200 (target.scene7.com) |
| nintendo-switch-2-pro-controller-black | Target | $89.99 / Budget | 200 (www.target.com) | 200 (target.scene7.com) |
| elgato-stream-deck-mk-2-black | Adorama | $119.99 / Midrange | HEAD 403 -> GET 403 (www.adorama.com) | 200 (www.adorama.com) |
| logitech-g-pro-x-superlight-2-wireless-gaming-mouse-white | Logitech G | $139.99 / Midrange | 200 (www.logitechg.com) | 200 (resource.logitechg.com) |
| steelseries-arctis-nova-7-wireless-gen-2-black | SteelSeries | $149.99 / Midrange | 200 (steelseries.com) | 200 (images.ctfassets.net) |
| samsung-990-pro-2tb-internal-ssd-pcie-gen-4x4-nvme | B&H Photo | $379.99 / Premium | 403 (www.bhphotovideo.com) | 200 (www.adorama.com) |
| hp-victus-15-6-inch-gaming-laptop-mica-silver | Best Buy | $829.99 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| apple-macbook-air-13-inch-m5-16gb-512gb-midnight | Best Buy | $1,099.00 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| apple-iphone-17e-256gb-white-unlocked | Apple | $699.00 / Premium | 200 (www.apple.com) | 200 (store.storeimages.cdn-apple.com) |
| roku-ultra-4k-streaming-player-with-voice-remote-pro-2nd-edition-black | Best Buy | $149.99 / Midrange | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| sonos-era-100-wireless-speaker-black | Crutchfield | $219.00 / Midrange | HEAD 403 -> GET 403 (www.crutchfield.com) | 200 (images.crutchfieldonline.com) |
| govee-rgbic-table-lamp | Target | $69.99 / Budget | 200 (www.target.com) | 200 (target.scene7.com) |
| gigabyte-gaming-a16-cmhi2us893sh | Best Buy | $1,029.99 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| asus-tuf-f16-fx608jmi-gaming-laptop | Best Buy | $1,389.99 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| gigabyte-gaming-a16-evhs3us894sh | Newegg | $1,499.99 / Premium | HEAD 403 -> GET connection closed (www.newegg.com) | 200 (c1.neweggimages.com) |
| ibuypower-trace-tbi5n5601-gaming-desktop | Best Buy | $1,499.99 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |
| cyberpowerpc-gma6000bstv6-gaming-desktop | Best Buy | $1,309.99 / Premium | timeout (no response, 2 attempts) (www.bestbuy.com) | 200 (pisces.bbystatic.com) |

## Bottom line

Catalog data is internally clean: no duplicates, no missing fields, tiers/prices/originalPrices/checked-dates/seller/availability all pass, disclosure present at site level, and all 32 images load. Publishing blockers are verification gaps, not proven breakage: 22 of 32 product links (16 Best Buy timeouts + 6 403s) need a real-browser check, the AirPods Pro 3 Target link slug contradicts its name, the VIZIO remote claim needs confirming, and the HP Victus warning expires January 8. No 404/410 anywhere.
