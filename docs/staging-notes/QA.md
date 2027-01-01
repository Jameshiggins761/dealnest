# Vyrovant staging QA — 2027-01-01

Local server: `http://127.0.0.1:8765/`  
GitHub Pages still serves **only `main`**. This branch was not published.

## Viewport checks

| Width | Horizontal overflow | Nav | Notes |
|---|---|---|---|
| 1440 | 0 | all 7 categories visible | Approved layout preserved; featured SteelSeries no longer shows a struck price |
| 1400 | 0 | all 7 visible | Previous 5px overflow fixed |
| 1366 | 0 | all 7 visible | |
| 1280 | 0 | all 7 visible | Variant A |
| 1024 | 0 | wraps to second visible row | |
| 768 | 0 | wraps; 44px targets | |
| 390 | 0 | swipe nav, 44px targets | Everyday Tech reachable by scroll |
| 375 | 0 | swipe nav, 44px targets | |

## Functional tests

See `functional-tests.json`. Summary: **40/40 pass**.

## Images and links

- 34/34 rendered product images loaded (31 grid + 3 featured).
- Homepage assets: no 4xx/5xx after adding `favicon.ico`.
- Retailer URLs are https, no affiliate tags. Automated retailer page opens were often blocked by Best Buy HTTP/2 errors, Walmart “Robot or human?”, or Cloudflare 403s. Those blocks are not treated as broken links. Owner reconciliation remains the price/stock source.

## Keyboard

- First Tab focuses the skip link.
- Skip link jumps to `#picks`.
- Focus ring remains the cyan `:focus-visible` outline.

## file:// preview

Opening `index.html` from disk loaded 31 picks via `products.js`.

## Not launch-ready

Publication, banner removal, legal wording, and image-rights still need James. Availability must be rechecked before launch.
