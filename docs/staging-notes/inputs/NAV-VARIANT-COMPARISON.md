# Vyrovant 1280px navigation: Variant A vs Variant B

Review-only comparison. Nothing was edited, implemented, published or sent. I copied Variant A, Variant B and the Govee base into a scratch folder (`/workspace/vyrovant-navcmp/`), served them on 127.0.0.1, and inspected them in headless Chrome via Playwright at 375, 390, 640, 720, 760–800, 1024, 1100, 1180, 1200–1280, 1366, 1399, 1400 and 1440px.

## What changed versus the Govee base

- **Variant A:** adds one CSS block only, inside `@media (min-width:761px) and (max-width:1399px)`. It lets the nav wrap, sets `overflow-x:visible`, a 2px gap, and smaller buttons (padding 9px 6px, font .77rem, 4px gap). No HTML or JavaScript changes.
- **Variant B:** adds a hidden-by-default `.catnav-more` rule, a CSS block for 761–1399px (positioned wrapper, smooth scroll, snap, 64px end padding, and the fade/chevron button style), `.catnav` to the reduced-motion rule, one `<button id="catNavMore">` in the header, and 16 lines of JavaScript that scroll the nav and swap the chevron and its label. No product, info-page or asset files differ in either variant.

## Comparison

| Requirement | Variant A (all fit) | Variant B (chevron) |
|---|---|---|
| 1. Approved 1440px look | **Pass.** My 1440px render is pixel-identical to the Govee base and to B. The packaged A 1440px screenshot is byte-identical to the reference. | **Pass.** Pixel-identical to the Govee base and to A at 1440px; the chevron is `display:none` from 1400px up. |
| 2. 1280px, no cut-off categories | **Pass.** All 7 categories fit on one row from 1210px to 1399px (Everyday Tech ends at x=1220 of 1280). From 761px to 1200px the nav wraps to a second fully visible row, so nothing is hidden at 1024, 1100 or 1180px. | **Concern.** At 1280px, Desks/Chairs is partly covered by the fade and Everyday Tech is fully hidden until the user scrolls or clicks the chevron. One click reveals Everyday Tech fully. The same applies at 1024, 1100, 1180 and 1366px; at 768px it takes two clicks. |
| 3. Mobile 390/375px | **Pass.** Same as the base: swipeable nav with the cyan chevron cue. Pixel-identical to B. | **Pass.** Same as A; B's chevron button is hidden at 760px and below. The cue is a visual hint only and is not clickable, in both variants. |
| 4. Keyboard and accessibility | **Pass.** Tab order is skip link, logo, search, then all 7 categories in order, all visible with a 3px cyan focus outline. Screen readers get all 7 buttons. | **Concern.** All 7 buttons are reachable and screen readers can reach the hidden ones, but at 1280px, tabbing to "Desks, Chairs, Lighting & Setup" leaves it mostly hidden behind the chevron, with its focus outline clipped. The chevron is a real `<button>` with the accessible name "Show more categories" (it becomes "Show earlier categories" at the end), but it sits outside the `Categories` navigation landmark and comes after the category buttons in tab order. |
| 4b. Reduced motion and 200% zoom | **Pass.** Reduced motion turns off smooth scrolling. At 200% zoom (tested as 640px and 720px layout widths) both use the mobile swipe nav. | **Pass.** Same; B also disables smooth scrolling on the nav itself. |
| 5. No unnecessary visual changes | **Pass, with a note.** CSS only. Between 761px and 1399px the nav text shrinks from 14.4px to 12.3px, and the header grows by about 38px where the nav wraps (1024–1200px). | **Concern.** Adds a new control, new JavaScript and a fade that covers part of a category at 761–1399px, and keeps the categories hidden until the user acts. |

## Recommendation

**Variant A.** It meets the core requirement directly: at 1280px every category is visible without any action, and at narrower mid-size widths the categories wrap onto a second row instead of being hidden. It is keyboard-safe, because every category and its focus outline is always visible. It is also the smaller change: CSS only, with no new control, script or tab stop. Variant B works and is accessible to screen readers, but it keeps categories hidden until the user discovers the chevron, and one focused category can be obscured by it.

The trade-off is that A uses smaller nav text (12.3px) between 761px and 1399px and a two-row header between 761px and 1200px. Neither affects the approved 1440px look.

## Suggested tweaks for A (not implemented)

- Check with James that the smaller 12.3px nav text and the two-row header at 761–1200px are acceptable, since they are visible changes at those widths.
- Optional: if the two-row header is unwanted, try slightly tighter spacing so one row fits further down, but only if it stays readable.
- Shared by all builds, not caused by either variant: at exactly 1400px the page is 5px wider than the viewport (Everyday Tech ends at x=1405). Consider checking widths just above 1400px before launch.
- Shared mobile note: nav buttons are 42px tall, just under the 44px touch-target guideline. Optional to increase.

## Decision

Neither variant is approved. This is a technical recommendation only; the choice stays with James and Gabriella.
