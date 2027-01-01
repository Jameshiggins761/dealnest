# Vyrovant staging changelog — Variant A remodel

Branch: `cursor/staging-remodel-variant-a-9e26`  
Base: `main` at `54045f1ef7d16c904852e932213c0776e46f82d4` (production, untouched)  
Status: staging review only. **Not published. Not launch-ready.**

## Catalog corrections (approved)

1. **Logitech G PRO X SUPERLIGHT 2 White (910-006636)** kept. Link now opens the White SKU: `https://www.logitechg.com/en-us/shop/p/pro-x2-superlight-wireless-mouse.910-006636`. Card shows **Temporarily sold out at Logitech (checked Dec 31, 2026)**. Price stays **$139.99**. Generic ZIP availability line remains.
2. **Current price only.** Removed every `originalPrice` / struck “was” amount from `products.json`, `products.js`, and card rendering. No MSRP, was, or save claims on cards.
3. **Govee** title remains **Govee RGBIC Smart Table Lamp 2S**.
4. Low-stock products kept. No new stock claims. Generic availability line kept. **Availability must be rechecked before launch.**

Owner reconciliation (Dec 31, 2026, 9:40 PM ET): all 31 prices matched staging. None remain UNVERIFIED. Logitech White stock is the sold-out exception.

## Site / technical

- Variant A redesign placed on this staging branch only. Served files: `index.html`, `products.json`, `products.js`, four info pages, `hero-setup.jpg`, `tiles/`, `images/products/`, `favicon.ico`, `CNAME` (`vyrovant.com`), `robots.txt`, `sitemap.xml`.
- Internal reports, QA scripts, Variant B reference, and screenshots live under `docs/staging-notes/` and are **not** in the local preview ZIP.
- Variant A nav finished: all 7 categories visible at 1280px; compact rules extended through 1439px to fix the 1400px 5px overflow; approved 1440px nav rules unchanged.
- Mobile/tablet touch targets raised to 44px without changing the 1440px layout.
- `<noscript>` note added. Canonical / Open Graph / Twitter tags added. Contact TikTok link uses `noopener noreferrer`. Info pages cross-link. Draft banners kept.
- Product images self-hosted as 600px WebP copies of the staged exact-model photos (~2.0 MB → ~0.45 MB). Emoji fallback and remote URL fallback kept.
- Fallback icons corrected for Stream Deck, Logitech mouse, SteelSeries headset, Samsung SSD, Sonos, Govee.
- VIZIO Walmart URL trimmed of non-affiliate tracking parameters. Switch 2 Pro Controller Target URL given the matching product slug.
- `products.js` added so the ZIP homepage works from `file://`.

## Intentionally not changed (owner approval)

Legal/privacy/terms/contact/buying-standards wording, draft-banner removal, “Honest Reviews” hero wording, Stream Deck category, image-rights decision, publication.

## Availability note

Checked dates remain **2026-12-31**. Recheck stock, shipping, and pickup before any launch.
