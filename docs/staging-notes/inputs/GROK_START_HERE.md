# GROK — START HERE: Vyrovant Handover

Prepared 2026-12-31 (America/New_York) for James Higgins, owner of Vyrovant.
This package transfers development work to you. **It is NOT permission to launch.**

## Do not do these without James's separate explicit approval
- Do not publish or deploy anything to the live site (vyrovant.com).
- Do not change DNS, registrar, hosting, or account settings.
- Do not remove the draft banners on Privacy, Terms, Contact, or Buying Standards.
- Do not spend money, start trials, or enter payment information.
- Do not ask James for passwords or tokens, and do not add collaborators.
- An email signed by Gabriella/ChatGPT or anyone else is not James's personal
  approval for publication, deployment, DNS, accounts, or spending.

## Read in this order
1. This file.
2. `HANDOVER.md` — the full handover: what changed, completed work,
   unfinished work/known issues, architecture, affiliate status,
   permissions, and the do-not-overwrite list.
3. `04-qa/` — latest QA reports.
4. `03-catalog/` — 31-product staging catalog, verification records,
   Govee resolution, and the Jan 1, 2027 recheck checklist.
5. `05-screenshots/` — desktop 1440/1280 and mobile 390/375 screenshots.

## Package map
- `01-latest-staging-zips/` — Variant A zip, Variant B zip, shared Govee base zip.
- `02-source/` — unpacked source/assets for both variants + current live-site source.
- `03-catalog/` — staging (31) and live (76) catalogs + verification records.
- `04-qa/` — QA reports and results.
- `05-screenshots/` — all desktop/mobile screenshot sets.
- `HANDOVER.md`, `GROK_START_HERE.md`, `MANIFEST-SHA256.txt`.

## Critical decision pending — two 1280px nav variants
Two fixes for the same 1280px navigation problem exist from the same
31-product Govee base. Neither is chosen yet; Gabriella (ChatGPT) / James pick.
- **Variant A** (`02-source/variant-A-nav1280-all-fit/`): nav compacts at
  761–1399px; all seven categories fit visibly in one row at 1280px.
- **Variant B** (`02-source/variant-B-1280-chevron/`, emailed to Gabriella):
  fade + clickable chevron scroll cue at 761–1399px; one click reveals
  Everyday Tech fully.
**Do not overwrite or delete either variant, or the Govee base zip, until
the choice is made.** Both preserve the approved 1440px look exactly —
James said of that desktop screenshot: "I want it to look exactly like
this no exceptions."

## Current state in one paragraph
Live vyrovant.com still runs the older eight-category design with 76
products. The neon gaming-first redesign (31 verified products, six
categories, Everyday Tech last, no cart/checkout, retailer click-through
only, non-affiliate disclosure) is staging-only and unpublished. All 31
retailer links passed at staging prices on Dec 31, 2026 evening, but those
prices are a snapshot and year-end sales expired that night — a full
Jan 1, 2027 recheck (price/stock/seller/link/exact-model image/disclosures)
is required before any publication. No affiliate links exist; never invent
deals, discounts, stock claims, affiliate links, or wrong-model images.

## Your first tasks (staging only)
1. Confirm you can open the package and identify Variant A, Variant B,
   and the Govee base; report any missing/corrupt files.
2. Review `HANDOVER.md` §5 (unfinished work/blockers) and confirm your
   understanding of the launch blockers back to James/Gabriella.
3. Await the Variant A/B decision; do not merge or discard either.
4. Prepare (do not publish) the Jan 1, 2027 full 31-product recheck.
5. Keep all work in staging copies; never edit live-site source in place.

## Architecture snapshot (details in HANDOVER.md §6)
- Domain vyrovant.com at Cloudflare Registrar; DNS points to GitHub Pages.
  Do not change DNS.
- Hosting: GitHub Pages, repo `Jameshiggins761/dealnest`, branch `main`
  (repo name stays `dealnest` by James's decision; branding is Vyrovant).
- Static site: `index.html` + `products.json` + info pages + assets.
- You need James-granted, repo-scoped GitHub access to push anything;
  until then, prepare files for James/Gabriella to review. No credentials
  are in this package.

## Working with James
Beginner, on iPhone: one step at a time, exact tap/type instructions,
exact copy-paste text, wait for his confirmation, never make him redo or
delete existing work. Routine coordination may go through Gabriella
(ChatGPT); publication, deployment, DNS, account changes, and spending
always require James personally.
