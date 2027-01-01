# Govee lamp mismatch — resolved in staging (not published)

## Finding
The staging photo is correct for the linked Target product, but the card name/description were wrong/generic.
- Target TCIN 92583304, $69.99, InStock when fetched Dec 31, 2026 (7:10 PM ET): https://www.target.com/p/govee-rgbic-table-lamp/-/A-92583304
- Target title is generic "Govee RGBIC Table Lamp" and its description (20 effects, Finger Sketch, "Aura") matches the older Govee Aura H6052 — Target copy error.
- The Target product photo/box itself reads "Govee Smart Table Lamp 2S, Supports RGBICWW, 64+ Scene Modes" (visually verified).
- Cross-verified exact product: Best Buy "Govee RGBIC Smart Table Lamp 2S", Model H8022AD1, SKU 6624249, sold by Best Buy, $69.99, InStock, 60+ scenes, touch/app/voice, Matter/Alexa/Google.

## Correction made (staging only)
- Name: Govee RGBIC Table Lamp → **Govee RGBIC Smart Table Lamp 2S**
- Description replaced Aura/20-effects copy with Model H8022AD1, TCIN, RGBICWW, 64+ scenes, app/touch/voice, music sync, DIY light art, plus note Target uses generic title while photo/box identifies 2S.
- Price $69.99, Target link, and Target photo unchanged (all verified matching).
- Catalog stays 31 products. No publish/deploy/DNS/banner removal.

## QA
Playwright/Chromium localhost, 1440/1280/390/375: 31 cards, "31 picks", 0px overflow, no JS errors at every viewport. Screenshots refreshed in qa-screenshots/.
Caveat unchanged: retailer photos don't load in sandbox screenshots (fallback panels); Govee photo itself was downloaded and visually verified separately.
