# Vyrovant post-launch live verification (read-only)

- Site: https://vyrovant.com
- Checked: Friday, Jan 1, 2027, about 1:44–2:05 AM ET
- Scope: read-only. Nothing in the repo, settings, DNS or site was changed. No email or message was sent. No CAPTCHA, login or retailer bot wall was bypassed. Live retailer prices were not re-verified (that's the 10:53 AM ET routine).

## Summary

The live site is the new Vyrovant redesign (Variant A), served from merge commit d06f171. All 31 product cards render with the correct name, price and retailer link. HTTPS works with a valid certificate. Layouts at 375, 390 and 1440 show no overflow, overlap or cut-off content.

One real problem: **placeholder mode is only partly working.** The homepage still downloads the hero photo (`hero-setup.jpg`) and all six category-tile photos (`tiles/tile-0.jpg` … `tile-5.jpg`) on every visit. If JavaScript is off, those photos are displayed. No product photo is loaded or shown by the page. Details are in section 3.

## 1. New design and deployed commit

| Check | Result |
|---|---|
| `git ls-remote` origin main | `d06f1713dc48dcd531088d395dc741759d21542c` (merge commit; parents 54045f1 and 1f927e6) |
| Live title | "Vyrovant | Gaming first. Tech second." (the old site was "Vyrovant \| Find gear worth your money") |
| Live files vs repo at d06f171 | Byte-identical: index.html, products.js, products.json, privacy.html, terms.html, buying-standards.html, contact.html, robots.txt, sitemap.xml, favicon.ico |
| Key sections | Hero "Gaming first. Tech second.", category tiles, Featured Gaming Picks (3 cards), "Verified Prices", Budget Gaming First with "31 picks", Shop Smarter guides, footer links to the four legal pages |
| Draft banners | None on any page |
| Server Last-Modified | Fri, 01 Jan 2027 06:39:51 GMT = 1:39 AM ET |

Result: **pass.**

## 2. Product cards, names, prices and retailer links

- `#picks` renders **31** product cards, and Featured renders 3. The counter says "31 picks".
- Every card's name, displayed price (`.price`) and "View product" link match live products.json exactly (0 mismatches).
- Live products.js and live products.json are identical to the repo at d06f171. Parsed, the two files are **deep-equal** (31 products each).
- #22 MacBook Air M5: **$1,099.00**, checked Jan 1, 2027. #31 CyberPowerPC GMA6000BSTV6: **$1,499.99**, checked Jan 1, 2027.
- Current price only: no `<s>`, `<del>` or `<strike>` elements, and no savings or "% off" text.
- Logitech G PRO X SUPERLIGHT 2 White (#19): the card shows "Temporarily sold out at Logitech (checked Dec 31, 2026)". It links to `https://www.logitechg.com/en-us/shop/p/pro-x2-superlight-wireless-mouse.910-006636`, and the page data names "PRO X SUPERLIGHT 2 - White" for 910-006636.
- Govee title: "Govee RGBIC Smart Table Lamp 2S". Pass.
- Cards use placeholder art (icon + product name). There are 0 `<img>` elements inside cards.
- Checked dates: 29 products Dec 31, 2026, and 2 products (MacBook Air, CyberPowerPC) Jan 1, 2027.

### Retailer link check (normal desktop Chrome User-Agent, HEAD, then GET)

None of the links is confirmed broken. No 404 and no dead domain.

| # | Product | Retailer | Result | Label |
|---|---|---|---|---|
| 1 | Logitech G321 | Best Buy | HEAD 200; GET timed out / HTTP2 reset | UNVERIFIED — MANUAL CHECK REQUIRED |
| 2 | ROG Xbox Ally X | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 3 | 8BitDo Ultimate 2C | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 4 | Razer BlackWidow V4 TKL | Newegg | 403 "Just a moment..." (bot wall) | UNVERIFIED — MANUAL CHECK REQUIRED |
| 5 | HyperX OMEN 27 OLED | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 6 | MINISFORUM NAB6 Lite | B&H | 403 "Just a moment..." (bot wall) | UNVERIFIED — MANUAL CHECK REQUIRED |
| 7 | Samsung Galaxy A17 5G | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 8 | Google Pixel 10a | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 9 | VIZIO Soundbar SE | Walmart | 307 to walmart.com/blocked, "Robot or human?" | UNVERIFIED — MANUAL CHECK REQUIRED |
| 10 | TCL 55 Q6LR | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 11 | AirPods Pro 3 | Target | 200, product title matches | OK |
| 12 | Philips Hue A19 2-pack | Target | 200, product title matches | OK |
| 13 | Anker Zolo Power Bank | Walmart | 307 to walmart.com/blocked, "Robot or human?" | UNVERIFIED — MANUAL CHECK REQUIRED |
| 14 | Anker Prime 100W | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 15 | SanDisk Portable SSD 1TB | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 16 | Sony DualSense | Target | 200, product title matches | OK |
| 17 | Switch 2 Pro Controller | Target | 200, product title matches | OK |
| 18 | Elgato Stream Deck MK.2 | Adorama | 403 | UNVERIFIED — MANUAL CHECK REQUIRED |
| 19 | Logitech SUPERLIGHT 2 White | Logitech G | 200, page is the White 910-006636 product | OK |
| 20 | SteelSeries Arctis Nova 7 Gen 2 | SteelSeries | 200, page contains the product name | OK |
| 21 | Samsung 990 PRO 2TB | B&H | 403 "Just a moment..." (bot wall) | UNVERIFIED — MANUAL CHECK REQUIRED |
| 22 | MacBook Air M5 | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 23 | iPhone 17e | Apple | 200, product title matches | OK |
| 24 | Roku Ultra | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 25 | Sonos Era 100 | Crutchfield | 403 "Just a moment..." (bot wall) | UNVERIFIED — MANUAL CHECK REQUIRED |
| 26 | Govee Smart Table Lamp 2S | Target | 200, product title matches | OK |
| 27 | GIGABYTE A16 CMHI2US893SH | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 28 | ASUS TUF F16 | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 29 | GIGABYTE A16 EVHS3US894SH | Newegg | 403 "Just a moment..." (bot wall) | UNVERIFIED — MANUAL CHECK REQUIRED |
| 30 | iBUYPOWER Trace | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| 31 | CyberPowerPC GMA6000BSTV6 | Best Buy | HEAD 200; GET timed out | UNVERIFIED — MANUAL CHECK REQUIRED |
| – | Contact: TikTok @vyrovantofficial | TikTok | 200 | OK |

Totals: 9 OK, 23 "UNVERIFIED — MANUAL CHECK REQUIRED" (15 Best Buy, 2 Newegg, 2 B&H, 2 Walmart, 1 Adorama, 1 Crutchfield), 0 confirmed broken. Best Buy answered HEAD with 200 for all 15 links, but GET never returned a body from this machine, so the page content couldn't be confirmed.

## 3. Placeholder mode and image loading

- products.js: `SHOW_UNLICENSED_IMAGES = false` and `SHOW_UNLICENSED_DECORATIVE_IMAGES = false`. All 31 products have `imageLicensed: false`.
- Product photos: **none requested and none displayed.** Cards show the icon and product-name placeholder.
- **Hero and tile art: requested and downloaded on every homepage load.** Chrome DevTools protocol shows the parser starts these requests from the `<link rel="preload" href="hero-setup.jpg" as="image">` in the head (line 8) and from the `<img src="tiles/tile-N.jpg">` tags (lines 201–206). All returned 200: hero about 88 KB, tiles about 11–13 KB each. At 1440, some tile downloads were aborted once the script removed their `src`, but the requests were still made.
- After the page script runs, `applyDecorativeImageGate()` adds `hide-decorative-images`, hides the hero and tile images and removes their `src`. The settled page shows the placeholder gradient, which the screenshots confirm.
- Before that script runs, the hero `<img>` is visible (`display: block`). On a throttled connection (about 400 kbps, 300 ms latency) it stayed visible for roughly 1.5 s. The early screenshot at about 1 s shows the hero box still dark, so I couldn't confirm the photo was painted in that window. The exposure is real in the DOM, but a visible flash wasn't captured.
- **JavaScript disabled:** the hero photo and all six tile photos are displayed (see `home_390_js-disabled_top.png`). The noscript note explains that picks need JavaScript.
- All image files are publicly reachable by direct URL (HEAD 200): hero-setup.jpg, the 6 tiles, all 31 `images/products/*.webp`, and og-image.png. og-image.png is the Vyrovant "V" logo, not product art.
- Third-party requests: **none** on any page at 390 or 1440. Legal pages load only their own HTML.
- Mixed content: none.
- Console errors and warnings: **none** on any page.

Homepage requests at 390 and 1440: document `/`, hero-setup.jpg, tiles/tile-0…5.jpg, products.js, products.json (plus favicon.ico).

## 4. HTTPS

| Check | Result |
|---|---|
| Certificate | Valid. Subject CN=vyrovant.com, SAN vyrovant.com and www.vyrovant.com. Issuer Let's Encrypt (YR1). Valid Dec 31, 2026 7:31 AM ET to Mar 31, 2027 8:31 AM ET. Verify OK, TLS 1.3 |
| https:// status | 200 for /, index.html, privacy, terms, buying-standards, contact, products.js, products.json, robots.txt, sitemap.xml, favicon.ico |
| http://vyrovant.com/ | **200 OK, no redirect** (same new-site body). http://vyrovant.com/privacy.html and /terms.html also 200 |
| https://www.vyrovant.com/ | 301 to https://vyrovant.com/ |
| http://www.vyrovant.com/ | 301 to **http://**vyrovant.com/ (stays on HTTP because apex HTTP doesn't redirect) |
| HSTS header | Not sent |
| Mixed content | None |

The missing HTTP-to-HTTPS redirect is the known Enforce HTTPS item waiting on James. It isn't a new finding.

## 5. Layouts (Playwright, Chrome headless)

Screenshots (full page):
- /workspace/vyrovant-handover/post-launch/home_375_full.png
- /workspace/vyrovant-handover/post-launch/home_390_full.png
- /workspace/vyrovant-handover/post-launch/home_1440_full.png
- /workspace/vyrovant-handover/post-launch/privacy_375_full.png
- /workspace/vyrovant-handover/post-launch/privacy_390_full.png
- /workspace/vyrovant-handover/post-launch/privacy_1440_full.png

Extra captures:
- /workspace/vyrovant-handover/post-launch/home_375_top.png
- /workspace/vyrovant-handover/post-launch/home_390_top.png
- /workspace/vyrovant-handover/post-launch/home_390_js-disabled_top.png (JavaScript off: hero photo visible)
- /workspace/vyrovant-handover/post-launch/home_390_slow-network_early.png (throttled load, about 1 s)

| Width | Page | Horizontal overflow | Card overlaps | Clipped text | Content spilling out of cards |
|---|---|---|---|---|---|
| 375 | Home | No (scrollWidth 375) | None | None | None |
| 390 | Home | No (390) | None | None | None |
| 1440 | Home | No (1440) | None | None | None |
| 375 / 390 / 1440 | Privacy | No | n/a | None | n/a |
| 320, 768, 1024, 1280 | Home | No | None | None | n/a |

The category nav buttons that sit past the right edge on mobile are inside the horizontally scrollable category bar. That's intended, and the page itself doesn't scroll sideways. The skip link is positioned off-screen until focused, which is intended. Visual review of the screenshots found no overlap or cut-off text. The desktop nav fits on one line at 1440.

Tap targets:
- Home: no target is under 24×24 px. The footer links (Privacy, Terms, Contact, Buying standards) are about 25 px tall, which meets the WCAG 2.2 AA 24 px minimum but is under the 44 px comfort size.
- Legal pages: text links are about 22 px tall. Inline text links are exempt from the WCAG target-size rule.

axe and Lighthouse: **not run.** Neither is installed on the box, and the task said to run them only if already present. The round6 staging results are the last recorded scores.

## Legal pages

| Page | Effective date | TikTok @vyrovantofficial | "[JAMES TO CONFIRM" | "Staging draft" | Banner |
|---|---|---|---|---|---|
| Privacy | January 1, 2027 | Yes | None | None | None |
| Terms | January 1, 2027 | n/a | None | None | None |
| Buying standards | January 1, 2027 | n/a | None | None | None |
| Contact | No effective-date line | Yes | None | None | None |

Terms has no governing-law or jurisdiction clause. The Contact page has no effective-date line, but the approved round7 Contact text didn't have one either, so this matches what was reviewed.

## 6. Problems and severity

### Needs immediate attention
1. **Placeholder mode leaks the hero and category-tile art.** Every homepage visit downloads `hero-setup.jpg` and `tiles/tile-0.jpg` … `tile-5.jpg`, which have no confirmed rights. With JavaScript disabled, they are displayed. Before the page script runs, the hero image is also visible in the DOM, though a visible flash wasn't captured. Product photos are not affected. A fix would mean changing the live site (for example, removing the preload and not putting `src` on the hero and tile images while the decorative flag is false, plus a noscript fallback). That needs Gabriella's and James's decision. Nothing was changed.

### Can wait
2. 23 of 31 retailer links are "UNVERIFIED — MANUAL CHECK REQUIRED" because of bot walls, Walmart's block page, or Best Buy GET timeouts. None is confirmed broken. A person can check them in a normal browser.
3. Minor: footer links are about 25 px tall, which meets the 24 px minimum.

### Known/accepted
4. http:// doesn't redirect to https://, and http://www goes to http://. This is Enforce HTTPS, pending James ticking it. Known before this check.
5. Image rights for the 31 product photos and the hero/tile art are still pending. The files stay in the repo and are reachable by direct URL. Known.
6. 29 products show the verification date Dec 31, 2026. The post-sale recheck is at 10:53 AM ET today.
7. With JavaScript disabled, product picks don't load. The page shows a noscript note. This is by design.

## Rollback reference
Revert merge commit d06f1713dc48dcd531088d395dc741759d21542c. The old site is 54045f1.

## Evidence files
- /workspace/vyrovant-handover/post-launch/post-launch-qa.json (network, console, layout, card data)
- /workspace/vyrovant-handover/post-launch/placeholder-detail.json (card details, JS-off and slow-network checks, image request initiators, direct file status)
- /workspace/vyrovant-handover/post-launch/link-check-post-launch.json (HEAD) and link-check-get-post-launch.json (GET)
- /workspace/vyrovant-handover/post-launch/live/ (downloaded live files) and repo-d06f171/ (repo export at d06f171)
