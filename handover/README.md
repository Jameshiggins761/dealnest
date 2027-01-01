# Vyrovant handover for Isabella (Muse)

Prepared: Friday, January 1, 2027.
Branch: `handover/isabella-2027-01-01`, created from live `main` at `27802c830fb6ad161c59d4034bee3970902e06d7`.
This branch is not the live site. GitHub Pages serves only `main`.

This package is for taking over Vyrovant. It is not legal advice. Do not describe the site as certified, compliant, or lawsuit-proof.

The repository is public. This package contains no passwords, tokens, or account secrets.

## 1. Repo, branches, and hosting

| Item | Value |
|---|---|
| Live site | https://vyrovant.com |
| Repo | https://github.com/Jameshiggins761/dealnest (public) |
| Live `main` | `27802c830fb6ad161c59d4034bee3970902e06d7` |
| Old site / rollback point before the redesign | `54045f1ef7d16c904852e932213c0776e46f82d4` |
| Redesign merge, PR #1 | `d06f1713dc48dcd531088d395dc741759d21542c` |
| Image hard-fix merge, PR #3 | `27802c830fb6ad161c59d4034bee3970902e06d7` |
| Hosting | GitHub Pages, served from the root of `main` |
| Custom domain file | `CNAME` contains `vyrovant.com` |
| DNS | Cloudflare DNS, A records pointing directly at GitHub. Cloudflare is not used as a proxy for the site. |
| Certificate | Let's Encrypt, valid through March 31, 2027 |

### Pull requests

| PR | State | Branch | Head | Notes |
|---|---|---|---|---|
| [#1](https://github.com/Jameshiggins761/dealnest/pull/1) | Merged | `cursor/staging-remodel-variant-a-9e26` | `1f927e6` | Redesign launch. Merge commit `d06f171`. |
| [#2](https://github.com/Jameshiggins761/dealnest/pull/2) | Open draft. Do not merge. | `cursor/affiliate-prep-9e26` | `bffd3e71603efffd26736ea7848b15bb269c9b6a` | Affiliate layer, all programs disabled. Must not merge until a program is approved and James explicitly approves the merge. |
| [#3](https://github.com/Jameshiggins761/dealnest/pull/3) | Merged | `cursor/placeholder-hard-fix-9e26` | `7752fb4` | Stopped serving unlicensed images. Merge commit `27802c8`. |

PR #2 was opened from `d06f171`. A local merge-tree of `bffd3e7` onto current `main` did not restore the deleted image files, but that is not approval to merge. PR #2 still must stay a draft until program approval.

### Every `cursor/*` branch

| Branch | Head | Purpose |
|---|---|---|
| `cursor/staging-remodel-variant-a-9e26` | `1f927e6a42285a25615c8f6f8bebde97709dc2b7` | Staging remodel, Variant A. Source of merged PR #1. |
| `cursor/affiliate-prep-9e26` | `bffd3e71603efffd26736ea7848b15bb269c9b6a` | Disabled affiliate prep. Source of draft PR #2. |
| `cursor/placeholder-hard-fix-9e26` | `7752fb43df05d328c8d6b29958c0925c34da66e3` | Image hard-fix. Source of merged PR #3. |

Do not modify or delete these branches as part of ordinary handover reading. New work goes on a new branch.

## 2. Completed work

### Rounds 1–7

The redesign was built on the staging branch, then merged only after James approved launch.

| Round | What landed | Recorded QA |
|---|---|---|
| 1 | Variant A staging remodel and approved catalog corrections. Stream Deck later moved to Desks/Chairs/Lighting/Setup. | Staging build and review. |
| 2 | Public tree cleaned of internal notes. Hero claim changed from Honest Reviews to Verified Prices. Image-rights inventory started. | Functional checks 54/54 pass. |
| 3 | Image-licence gates. Retailer hotlink fallback removed. Rights-clear `og-image.png`. | Functional checks 66/66 pass. |
| 4 | Legal wording drafts for privacy, terms, contact, and buying standards, describing the real code. Affiliate disclosure said none were used. TikTok outbound link disclosed. | Functional checks 71/71 pass. |
| 5 / 5b | Placeholder mode on (`SHOW_UNLICENSED_IMAGES` and `SHOW_UNLICENSED_DECORATIVE_IMAGES` false). Banner-removal patch prepared. Legal wording corrected for placeholder-mode photos. | Functional checks 71/71 pass. |
| 6 | Best Buy recheck: MacBook Air M5 check date January 1, 2027; CyberPowerPC GMA6000BSTV6 price `$1,499.99`, checked January 1, 2027. | Functional checks 71/71 pass. Axe 0 violations. Lighthouse 100s on the round 6 staging run. |
| 7 | Contact confirmed as TikTok `@vyrovantofficial`. Privacy discloses GitHub Pages IP logging. Children paragraph updated. Effective date January 1, 2027. James chose to delete the Terms governing-law bracket with no replacement. Staging draft banners removed. | 71 pass, 1 fail, 72 checks. The only failure was the stale file-count expectation: the script expected 50 files and the tree had 53. Axe on all 5 pages: 0 violations. Lighthouse desktop and mobile: 100 / 100 / 100 / 100. |

Round 7 results: `handover/tests/results/functional-tests-round7.json`.

### Legal finalization, banners, and launch

- Privacy, Terms, and Buying standards use effective date January 1, 2027.
- Contact method is TikTok `@vyrovantofficial`. No email or street address was added.
- Terms has no governing-law or liability clause. None was invented.
- `[JAMES TO CONFIRM` and staging draft banners were removed before launch.
- James approved the redesign launch. PR #1 was merged as `d06f171`. The previous live commit was `54045f1`.

Legal markdown copies of the launched pages are in `handover/docs/privacy.md`, `terms.md`, `buying-standards.md`, and `contact.md`.

### Image hard-fix

Post-launch verification on `d06f171` found that the homepage still downloaded `hero-setup.jpg` and the six tile photos, including when JavaScript was off. See `handover/docs/POST-LAUNCH-VERIFICATION.md`. That document describes the site **before** the hard-fix.

PR #3 then:

- removed the hero preload and the hero/tile image tags
- deleted `hero-setup.jpg`, `tiles/tile-0.jpg` through `tile-5.jpg`, and all 31 `images/products/*.webp` files from the published tree
- left `og-image.png` and `favicon.ico`

After the merge, live checks on `27802c8` found:

- all 38 removed image URLs return 404 on https://vyrovant.com and on the GitHub Pages URL
- Playwright with JavaScript on: 31 product cards; requests were only `/`, `products.js`, and `products.json`
- Playwright with JavaScript off: the only request was `/`
- `https://vyrovant.com/hero-setup.jpg` returns 404

Proof files:

- `handover/tests/results/placeholder-hard-fix-network.json` (branch server, before merge)
- `handover/tests/results/placeholder-hard-fix-live-network.json` (live site, after merge)

The deleted image files remain in git history at `d06f171`. Do not restore them until image rights are cleared.

`IMAGE-RIGHTS.md` was written while those files were still in the tree. Treat its file list as the rights inventory, and treat live `main` as no longer publishing those files.

## 3. Outstanding tasks and blockers

1. **Enforce HTTPS is not ticked.** Rechecked during this handover: `http://vyrovant.com/` returns 200 with no redirect to HTTPS. Turning on GitHub Pages Enforce HTTPS needs James signed in to GitHub. Do not change Pages, DNS, or other settings without his explicit approval.
2. **29 products still carry check date 2026-12-31.** Only MacBook Air M5 and CyberPowerPC GMA6000BSTV6 are dated 2027-01-01.
3. **23 retailer links are `UNVERIFIED — MANUAL CHECK REQUIRED`.** Bot walls, Walmart's block page, or Best Buy GET timeouts. None is confirmed broken. A person should check them in a normal browser. Do not bypass CAPTCHAs, logins, or retailer restrictions.
4. **Image rights are unresolved.** Placeholder mode is on, and the unlicensed files are no longer published. Rights are still needed before any product, hero, or tile photo is restored.
5. **Affiliate signups are not done.** Amazon, Newegg, and Best Buy are not approved. PR #2 stays disabled and unmerged.
6. **File-count test expectation is stale.** Round 7 expected 50 public files and saw 53. The affiliate safety test expected 53 and passed on the PR #2 tree. Live `main` now has 12 tracked files after the image deletion. Update the expectation before treating that check as a release gate.
7. **Footer links are about 25 px tall.** That meets the WCAG 2.2 AA 24 px minimum and is under the 44 px comfort size.
8. **Claims audit, privacy-versus-behavior review, and the full risk register are not finished.** See section 5.
9. **HTTP still serves the site.** HSTS is not sent. `http://www.vyrovant.com/` redirects to `http://vyrovant.com/`.

## 4. 31-product audit requirements

Gabriella's audit rules:

- Verify the name, exact model, specs, price, seller, and availability against the retailer or manufacturer page.
- Record the evidence URL and the check time in ET.
- Show the current price only. No crossed-out prices and no savings claims.
- Remove unsubstantiated claims.
- Do not bypass CAPTCHAs, logins, or retailer restrictions.
- Never call a link broken unless that is confirmed.
- Keep the Logitech White exact-White link and its sold-out label: `https://www.logitechg.com/en-us/shop/p/pro-x2-superlight-wireless-mouse.910-006636`.
- The Govee title must include `Smart Table Lamp 2S`.
- The Stream Deck stays in Desks/Chairs/Lighting/Setup.
- Do not add or remove products. The catalog stays at 31.
- `products.js` and `products.json` must match exactly. On current `main` they parse as deep-equal, 31 products each.

This table was generated from live `products.json` at `27802c8`. Prices and dates are the stored values, not a new retailer recheck.

| # | id | name | retailer | link | current price | check date |
|---|---|---|---|---|---|---|
| 1 | `logitech-g321` | Logitech G321 LIGHTSPEED Wireless Gaming Headset — Black | Best Buy | https://www.bestbuy.com/product/logitech-g321-lightspeed-wireless-over-the-earbluetooth-gaming-headset-for-windows-ps4-ps5-nintendo-switch-mobile-black/J7H7ZYL85V | $59.99 | 2026-12-31 |
| 2 | `rog-xbox-ally-x` | ROG Xbox Ally X 7-inch FHD 120Hz Gaming Handheld | Best Buy | https://www.bestbuy.com/product/rog-xbox-ally-x-7-fhd-120hz-gaming-handheld-3-month-xbox-game-pass-premium-amd-ryzen-ai-z2-extreme-24gb-ram-1tb-ssd/JJGHGPLVHW/sku/6642253 | $999.99 | 2026-12-31 |
| 3 | `8bitdo-ultimate-2c` | 8BitDo Ultimate 2C Wireless Controller — Transparent Black | Best Buy | https://www.bestbuy.com/product/8bitdo-ultimate-2c-wireless-controller-for-android-and-windows-with-hall-effect-joysticks-transparent-black/CZY3JSJHGP | $29.99 | 2026-12-31 |
| 4 | `razer-blackwidow-v4-tkl` | Razer BlackWidow V4 TKL Wireless Gaming Keyboard — Black | Newegg | https://www.newegg.com/p/N82E16823114140 | $99.99 | 2026-12-31 |
| 5 | `hyperx-omen-27-oled` | HyperX OMEN 27-inch OLED QHD 240Hz Gaming Monitor — Black | Best Buy | https://www.bestbuy.com/product/hyperx-omen-27-oled-qhd-240hz-0-03ms-gtg-g-sync-compatible-gaming-monitor-with-adjustable-height-displayport-hdmi-black/JJGTWPFSC2/sku/6669985 | $499.99 | 2026-12-31 |
| 6 | `minisforum-nab6-lite` | MINISFORUM NAB6 Lite Mini Desktop | B&H Photo | https://www.bhphotovideo.com/c/product/1940101-REG/miniforum_nab6_lite_16_512_nab6_lite_mini_desktop.html | $639.00 | 2026-12-31 |
| 7 | `samsung-galaxy-a17-5g` | Samsung Galaxy A17 5G 128GB Unlocked — Blue | Best Buy | https://www.bestbuy.com/product/samsung-galaxy-a17-5g-128gb-unlocked-blue/JJGRF3QS2T/sku/6665488 | $269.99 | 2026-12-31 |
| 8 | `google-pixel-10a` | Google Pixel 10a 128GB Unlocked — Obsidian | Best Buy | https://www.bestbuy.com/product/google-pixel-10a-128gb-unlocked-obsidian/J39TC8CKQW/sku/6668565 | $599.00 | 2026-12-31 |
| 9 | `vizio-sv210y-08` | VIZIO All-in-One 2.1 Soundbar SE — Black | Walmart | https://www.walmart.com/ip/VIZIO-All-in-One-2-1-Soundbar-SE-w-Dolby-Atmos-DTS-X-Bluetooth-NEW-SV210Y-0808/7776357517 | $128.00 | 2026-12-31 |
| 10 | `tcl-55q6lr` | TCL 55-inch Class Q6LR 4K UHD HDR QLED Smart TV with Roku TV | Best Buy | https://www.bestbuy.com/product/tcl-55-class-q6lr-series-4k-uhd-hdr-qled-smart-tv-with-roku-tv-2026/J36QYTHWG5/sku/6684139 | $299.99 | 2026-12-31 |
| 11 | `apple-airpods-pro-3` | Apple AirPods Pro 3 with MagSafe USB-C Case — White | Target | https://www.target.com/p/ap2022-true-wireless-bluetooth-headphones/-/A-85978609 | $199.99 | 2026-12-31 |
| 12 | `philips-hue-essentials-a19-2pack` | Philips Hue Essentials Color A19 Bulbs — 2-Pack | Target | https://www.target.com/p/philips-2pk-hue-essentials-color-a19/-/A-95100699 | $29.99 | 2026-12-31 |
| 13 | `anker-zolo-power-bank-10000` | Anker Zolo Power Bank 10,000mAh — Black | Walmart | https://www.walmart.com/ip/Anker-10-000-mAh-Power-Bank-with-built-in-USB-C-cable-22-5W/18107252699 | $25.88 | 2026-12-31 |
| 14 | `anker-prime-foldable-charger-100w` | Anker Prime Foldable USB-C Charger 100W — Silver | Best Buy | https://www.bestbuy.com/product/anker-prime-foldable-usb-c-charger-3-ports-100w-max-compact-wall-charger-silver/JJ858RY6P6 | $69.99 | 2026-12-31 |
| 15 | `sandisk-portable-ssd-1tb` | SanDisk 1TB Portable SSD — Black | Best Buy | https://www.bestbuy.com/product/sandisk-1tb-portable-ssd-speeds-up-to-1000-mb-s-up-to-2-meter-drop-protection-black/JXJ62CQ4VF | $159.99 | 2026-12-31 |
| 16 | `sony-dualsense-wireless-controller-for-playstation-5-white-black` | Sony DualSense Wireless Controller for PlayStation 5 — White/Black | Target | https://www.target.com/p/dualsense-wireless-controller-for-playstation-5-white-black/-/A-81114477 | $74.99 | 2026-12-31 |
| 17 | `nintendo-switch-2-pro-controller-black` | Nintendo Switch 2 Pro Controller — Black | Target | https://www.target.com/p/nintendo-switch-2-pro-controller/-/A-94704613 | $89.99 | 2026-12-31 |
| 18 | `elgato-stream-deck-mk-2-black` | Elgato Stream Deck MK.2 — Black | Adorama | https://www.adorama.com/elgato-stream-deck-mk2-keypad-15-lcd-keys/p/eg10gba9901 | $119.99 | 2026-12-31 |
| 19 | `logitech-g-pro-x-superlight-2-wireless-gaming-mouse-white` | Logitech G PRO X SUPERLIGHT 2 Wireless Gaming Mouse — White | Logitech G | https://www.logitechg.com/en-us/shop/p/pro-x2-superlight-wireless-mouse.910-006636 | $139.99 | 2026-12-31 |
| 20 | `steelseries-arctis-nova-7-wireless-gen-2-black` | SteelSeries Arctis Nova 7 Wireless Gen 2 — Black | SteelSeries | https://steelseries.com/gaming-headsets/arctis-nova-7-gen-2?color=black&primaryPlatform=pc | $149.99 | 2026-12-31 |
| 21 | `samsung-990-pro-2tb-internal-ssd-pcie-gen-4x4-nvme` | Samsung 990 PRO 2TB Internal SSD PCIe Gen 4x4 NVMe | B&H Photo | https://www.bhphotovideo.com/c/product/1726548-REG/samsung_mz_v9p2t0b_am_2tb_990_pro_pcie.html | $379.99 | 2026-12-31 |
| 22 | `apple-macbook-air-13-inch-m5-16gb-512gb-midnight` | Apple MacBook Air 13-inch M5 16GB/512GB — Midnight | Best Buy | https://www.bestbuy.com/product/apple-macbook-air-13-inch-laptop-m5-chip-with-10-core-cpu-and-8-core-gpu-16gb-memory-512gb-ssd-midnight/JJGCQLKXL7/sku/6397846 | $1,099.00 | 2027-01-01 |
| 23 | `apple-iphone-17e-256gb-white-unlocked` | Apple iPhone 17e 256GB - White (Unlocked) | Apple | https://www.apple.com/shop/buy-iphone/iphone-17e/6.1-inch-display-256gb-white-unlocked | $699.00 | 2026-12-31 |
| 24 | `roku-ultra-4k-streaming-player-with-voice-remote-pro-2nd-edition-black` | Roku Ultra 4K Streaming Player with Voice Remote Pro — Black | Best Buy | https://www.bestbuy.com/product/roku-ultra--4k-hdr10-dolby-vision-atmos-streaming-device-with-rechargeable-backlit-voice-remote-pro-free-live-tv-2024-black/J3PFCJQS76/sku/6595009 | $149.99 | 2026-12-31 |
| 25 | `sonos-era-100-wireless-speaker-black` | Sonos Era 100 Wireless Speaker — Black | Crutchfield | https://www.crutchfield.com/p_616ERA100B/Sonos-Era-100-Black.html | $219.00 | 2026-12-31 |
| 26 | `govee-rgbic-smart-table-lamp-2s` | Govee RGBIC Smart Table Lamp 2S | Target | https://www.target.com/p/govee-rgbic-table-lamp/-/A-92583304 | $69.99 | 2026-12-31 |
| 27 | `gigabyte-gaming-a16-cmhi2us893sh` | GIGABYTE GAMING A16 CMHI2US893SH | Best Buy | https://www.bestbuy.com/product/gigabyte-gaming-a16-16-165hz-1920x1200-wuxga-intel-core-i7-13620h-512gb-ssd-16gb-ddr5-ram-geforce-rtx-4050-black-steel/J3GWPQCCVJ/sku/6632144 | $1,029.99 | 2026-12-31 |
| 28 | `asus-tuf-f16-fx608jmi-gaming-laptop` | ASUS TUF F16 FX608JMI Gaming Laptop | Best Buy | https://www.bestbuy.com/product/asus-tuf-gaming-f16-16-144hz-fhd-gaming-laptop-intel-core-i7-14650hx-2024-16gb-memory-geforce-rtx-5060-512gb-storage-jaegar-gray/JJGHGSJ7WR/sku/6673588 | $1,389.99 | 2026-12-31 |
| 29 | `gigabyte-gaming-a16-evhs3us894sh` | GIGABYTE GAMING A16 EVHS3US894SH | Newegg | https://www.newegg.com/gigabyte-16-0-geforce-rtx-5060-laptop-gpu-intel-core-ultra-9-185h-16gb-memory-1tb-nvme-ssd/p/N82E16834233651 | $1,499.99 | 2026-12-31 |
| 30 | `ibuypower-trace-tbi5n5601-gaming-desktop` | iBUYPOWER Trace TBI5N5601 Gaming Desktop | Best Buy | https://www.bestbuy.com/product/ibuypower-trace-gaming-desktop-pc-intel-core-ultra-5-225f-2025-nvidia-geforce-rtx-5060-8gb-16gb-ddr5-1tb-ssd-storage-black/J3R75JYS7C/sku/6668977 | $1,499.99 | 2026-12-31 |
| 31 | `cyberpowerpc-gma6000bstv6-gaming-desktop` | CyberPowerPC GMA6000BSTV6 Gaming Desktop | Best Buy | https://www.bestbuy.com/product/cyberpowerpc-gaming-desktop-amd-ryzen-7-8700f-2024-amd-radeon-rx-9060-8gb-16gb-ddr5-memory-1tb-ssd-storage-black/J3GWTS9P28/sku/6685767 | $1,499.99 | 2027-01-01 |

## 5. Remaining legal and safety review

Gabriella's 10 points. Done means the stated control is in place. Not done means the review or decision is still open. Nothing here means the site is certified or lawsuit-proof.

| # | Point | Status |
|---|---|---|
| 1 | PR #2 stays draft, and all affiliate programs stay disabled. | Done for now. PR #2 is an open draft at `bffd3e7`. Config has Amazon, Newegg, and Best Buy `enabled: false` with null tags. |
| 2 | Amazon-linked products never show static prices. | Done in PR #2 code, not live. If an Amazon affiliate link is active, the card shows `See current price on Amazon` and the Verified Prices claim is hidden. Live `main` has no Amazon links. The business decision on static Amazon prices is still open. |
| 3 | Affiliate domain allowlist. | Done in `bffd3e7`. HTTPS only, no userinfo, hosts limited to `amazon.com`; `newegg.com` and `click.linksynergy.com`; `bestbuy.com` and `sjv.io`. Not on live `main`. |
| 4 | Disclosures clear and adjacent to affiliate links. | Done in PR #2 code, gated so they appear only when an affiliate link is actually rendered. Not live, because no affiliate link is live. |
| 5 | Claims audit of all 31 products. | Not done. |
| 6 | Unlicensed images disabled, including preload. | Done on live `27802c8`. Placeholder flags are false, preload and image tags are gone, and the files were removed from the published tree. Direct URLs for the removed files return 404. |
| 7 | Privacy review against actual behavior, host logs, and future affiliate tracking. | Not done as a finished review. The launched privacy page describes no analytics, cookies, or local storage, discloses GitHub Pages IP logging, and says product links are not affiliate links. A written comparison against current live behavior, including the post-hard-fix file set, was not completed. |
| 8 | Terms prepared for a South Carolina attorney, with no invented governing-law or liability language. | Packet prepared: `handover/docs/TERMS-ATTORNEY-REVIEW.md`. Attorney review itself is not done. Live Terms still omit governing law and liability. |
| 9 | Staging only for unapproved changes. | Done for the affiliate work and this handover branch. Live changes still need James's explicit approval. |
| 10 | Full risk register covering Legal, Privacy, Advertising/FTC, IP, Accessibility, and Technical/security, with severity and owner. | Not done. |

## 6. Affiliate status

PR #2, branch `cursor/affiliate-prep-9e26`, commit `bffd3e7`, adds:

- `affiliate-config.js` and `affiliate-config.json`, all programs disabled
- `affiliate.js`, which builds links only when a program is enabled and the URL passes the allowlist
- gated disclosure markup
- `rel="sponsored noopener"` on affiliate links
- Amazon static-price suppression

Default retailer URLs stay unchanged while programs are disabled. Affiliate tests: 23/23 pass. Affiliate safety tests: 25/25 pass.

### Gated disclosure wording in `bffd3e7`

These strings stay hidden unless at least one product link is actually rendered as an affiliate link.

Homepage notices:

> Affiliate disclosure: Some product links on this page are affiliate links. If you buy through them, Vyrovant may earn a commission at no extra cost to you.

When Amazon produced a link, the Amazon sentence is added:

> As an Amazon Associate I earn from qualifying purchases.

Each affiliate card shows:

> Affiliate link. Vyrovant may earn a commission if you buy through this link.

Amazon cards also append the Amazon Associate sentence.

`handover/docs/AFFILIATE-SETUP.md` records an earlier card phrase, `Affiliate link`. The shipped PR #2 code uses the longer card sentence above.

Until a program is approved and a real link is active, live pages keep the statement that product links are not affiliate links.

### James's signup steps

From `handover/docs/AFFILIATE-SETUP.md`:

1. Amazon first: apply at https://affiliate-program.amazon.com/. List vyrovant.com and, if used, the exact TikTok URL. Amazon's public help pages say the application is checked after qualified sales, with at least three qualified sales in the first 180 days. After approval, provide the real Associates tag. Do not put a placeholder tag on the live site. Record an ASIN only for a product that actually has an Amazon listing. Do not guess ASINs.
2. Newegg second: apply through the Rakuten signup linked from https://www.newegg.com/promotions/affiliate_program/affiliate.html. After approval, provide the approved tracking template or deep links for the two current Newegg products.
3. Best Buy / Impact later: apply from Best Buy's publisher program page. Use only the links Impact provides. If Best Buy requires its publisher graphic, use only the graphic Best Buy supplies.

No program is approved. Do not enable a program from this handover.

### Open Amazon static-price decision

Amazon's program policies restrict showing prices unless Amazon serves that data or it comes from the approved API under that license. Vyrovant currently stores static checked prices. PR #2 therefore hides the static price on an Amazon affiliate card and shows `See current price on Amazon`. Gabriella and James still need to decide whether that approach is the one to keep before any Amazon link is enabled. Until then, Amazon stays disabled.

## 7. Testing results and known issues

| Check | Result |
|---|---|
| Round 7 functional | 71 pass, 1 fail. Failure: public tree file count expected 50, actual 53. |
| Round 7 axe | 0 violations on index, privacy, terms, contact, buying-standards. |
| Round 7 Lighthouse desktop and mobile | 100 performance, accessibility, best practices, SEO. |
| Round 7 internal links | `handover/tests/results/link-check-round7.json`: no internal fails. |
| Affiliate default tests | 23/23 pass. |
| Affiliate safety tests | 25/25 pass. |
| Affiliate axe | 0 violations on all 5 pages. |
| Affiliate Lighthouse desktop and mobile | 100 / 100 / 100 / 100. |
| Hard-fix network, JS on and off | 0 unlicensed image requests. |
| Live hard-fix, after merge | 38 removed image URLs return 404. Homepage requests no unlicensed images. |
| Post-launch verification | Saved verbatim in `handover/docs/POST-LAUNCH-VERIFICATION.md`. It describes `d06f171`, including the image leak that PR #3 later fixed. |
| HTTPS | Certificate valid through March 31, 2027. HTTP still returns 200 with no redirect. |
| Known UI issue | Footer links about 25 px tall. |
| Known catalog issues | 29 check dates still 2026-12-31. 23 retailer links unverified, none confirmed broken. |

Screenshots in `handover/tests/screenshots/`:

- `live_home_390_full.png` and `live_home_1440_full.png`: live homepage after the hard-fix, placeholder cards. These two files were palette-compressed so the branch stays under the size limit.
- `placeholder_hard_fix_1440_top.png` and `placeholder_hard_fix_1440_nojs.png`: hard-fix branch, JavaScript on and off.
- `round7_390_top.png` and `round7_1440_top.png`: round 7 placeholder homepage.
- `round7_privacy_390_full.png`: launched privacy page.
- `round6_cyberpowerpc_card.png`: CyberPowerPC card at `$1,499.99`, checked January 1, 2027.

Earlier full-page shots that show product photos were left out of this public branch on purpose.

## 8. Safe continuation

1. Work on a new branch. Do not commit to `main` directly.
2. Open draft pull requests only.
3. Do not merge, deploy, publish, or change Pages, DNS, or repository settings without James's explicit approval.
4. Do not merge PR #2 until a program is approved and James explicitly approves that merge.
5. Do not restore unlicensed images.
6. Do not add analytics, cookies, or third-party trackers unless that change is separately approved and the privacy page is updated first.
7. Keep `products.js` and `products.json` identical. Do not add or remove products unless James approves a catalog change.

### Rollback

These commands change `main` and the live site. Run them only with James's explicit approval.

Roll back the image hard-fix, returning `main` to the redesign merge:

```bash
git checkout main
git pull origin main
git revert -m 1 27802c830fb6ad161c59d4034bee3970902e06d7
```

Roll back the redesign launch, returning toward the old site. If the hard-fix is still on `main`, revert that merge first, then:

```bash
git revert -m 1 d06f1713dc48dcd531088d395dc741759d21542c
```

The old site commit is `54045f1ef7d16c904852e932213c0776e46f82d4`. A revert creates a new commit. It does not rewrite history. After a revert is pushed to `main`, GitHub Pages republishes from `main`.

### Run the QA suite locally

The copied scripts expect the site checkout at `/workspace` and a local server at `http://127.0.0.1:8765/`.

```bash
git clone https://github.com/Jameshiggins761/dealnest.git
cd dealnest
git checkout main
python3 -m http.server 8765
```

In another shell, from the checkout:

```bash
python3 handover/tests/scripts/round7-qa.py
python3 handover/tests/scripts/affiliate-qa.py
python3 handover/tests/scripts/affiliate-safety-qa.py
```

`round7-qa.py` still expects a public file count of 50. On current `main` that check will fail because the image files were removed. Affiliate scripts must be run on the affiliate branch, where `affiliate-config.js` exists.

`round7-axe-links.py` also expects axe-core at `/tmp/vyrovant-audit/node_modules/axe-core/axe.min.js`.

Serve the branch under test, not this handover branch, when checking the live site files. This handover branch adds the `handover/` folder, which must not be published as the site.

### Download this package

- Branch: https://github.com/Jameshiggins761/dealnest/tree/handover/isabella-2027-01-01
- README: https://github.com/Jameshiggins761/dealnest/blob/handover/isabella-2027-01-01/handover/README.md
- Branch archive: https://github.com/Jameshiggins761/dealnest/archive/refs/heads/handover/isabella-2027-01-01.zip
- Single-file package: https://github.com/Jameshiggins761/dealnest/raw/handover/isabella-2027-01-01/handover/vyrovant-handover-2027-01-01.zip

The committed ZIP contains the `handover/` folder except the ZIP itself.

## 9. Ground rules from Gabriella and James

- Legal risk reduction comes before affiliate revenue.
- Do not push to `main`, merge, publish, deploy, or change DNS or settings unless James explicitly approves that live change.
- Draft pull requests only for unapproved work.
- PR #2 stays a draft and unmerged until program approval.
- Do not invent prices, specs, sellers, ASINs, legal clauses, or image rights.
- Show the current price only.
- Do not bypass CAPTCHAs, logins, or retailer restrictions.
- Do not call a link broken unless that is confirmed.
- Keep unlicensed images unpublished.
- Do not describe the site as certified, compliant, or lawsuit-proof.
- The repository is public. Do not commit secrets, passwords, tokens, or private contact details.
- Gabriella's product-audit and legal-review rules in sections 4 and 5 still apply.

## Package contents

- `handover/README.md` — this document
- `handover/docs/` — affiliate notes, attorney packet, image rights, legal wording history, launched legal markdown, post-launch verification
- `handover/tests/` — QA scripts, latest result JSON, and key screenshots
- `handover/vyrovant-handover-2027-01-01.zip` — ZIP of this folder
