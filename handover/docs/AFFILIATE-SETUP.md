# Vyrovant affiliate setup notes

Status: research and implementation prep only. Vyrovant is not approved by Amazon Associates, Newegg, or Best Buy. No live affiliate tag or tracking ID is installed. Default site links remain the current retailer URLs.

This note is a review artifact. It is not part of the public site.

## Current catalog

All 31 products currently link to Best Buy, Target, Newegg, B&H Photo, Walmart, Adorama, Logitech G, SteelSeries, Apple, or Crutchfield. None currently links to Amazon, and no product record contains an Amazon ASIN. ASINs were not guessed.

Products with no Amazon listing data recorded:

- logitech-g321
- rog-xbox-ally-x
- 8bitdo-ultimate-2c
- razer-blackwidow-v4-tkl
- hyperx-omen-27-oled
- minisforum-nab6-lite
- samsung-galaxy-a17-5g
- google-pixel-10a
- vizio-sv210y-08
- tcl-55q6lr
- apple-airpods-pro-3
- philips-hue-essentials-a19-2pack
- anker-zolo-power-bank-10000
- anker-prime-foldable-charger-100w
- sandisk-portable-ssd-1tb
- sony-dualsense-wireless-controller-for-playstation-5-white-black
- nintendo-switch-2-pro-controller-black
- elgato-stream-deck-mk-2-black
- logitech-g-pro-x-superlight-2-wireless-gaming-mouse-white
- steelseries-arctis-nova-7-wireless-gen-2-black
- samsung-990-pro-2tb-internal-ssd-pcie-gen-4x4-nvme
- apple-macbook-air-13-inch-m5-16gb-512gb-midnight
- apple-iphone-17e-256gb-white-unlocked
- roku-ultra-4k-streaming-player-with-voice-remote-pro-2nd-edition-black
- sonos-era-100-wireless-speaker-black
- govee-rgbic-smart-table-lamp-2s
- gigabyte-gaming-a16-cmhi2us893sh
- asus-tuf-f16-fx608jmi-gaming-laptop
- gigabyte-gaming-a16-evhs3us894sh
- ibuypower-trace-tbi5n5601-gaming-desktop
- cyberpowerpc-gma6000bstv6-gaming-desktop

Current Newegg products, which would need an approved Newegg deep link later:

- razer-blackwidow-v4-tkl
- gigabyte-gaming-a16-evhs3us894sh

Current Best Buy products, which would need an approved Impact deep link later: the 15 products whose retailer is Best Buy.

## 1. Amazon Associates, first priority

Signup: https://affiliate-program.amazon.com/ — Amazon’s help page says to open that site and use “Join Now for Free.” Source: https://affiliate-program.amazon.com/help/node/topic/GYV3PYEB9BWM2L6J

Network: Amazon’s own Associates program, not Impact or Rakuten.

Eligibility and site requirements, from Amazon’s public pages:

- After signup, Amazon checks the application once the site has driven qualified sales. Amazon requires at least three qualified sales within the first 180 days. Personal orders do not qualify. Source: https://affiliate-program.amazon.com/help/node/topic/G8TW5AE9XL2VX9VM
- A separate Amazon help page says the application can be withdrawn if there are not enough qualifying sales for 180 days after the application, and a rejected account or Associates ID cannot be reinstated. Source: https://affiliate-program.amazon.com/help/node/topic/G7MJTPEP9NC3YKMG
- Sites must be publicly available and have robust original content. Amazon’s review page says a good rule of thumb is at least 10 posts, and website content must be recent, generally within the last 60 days. The applicant must own the website. Source: https://affiliate-program.amazon.com/help/node/topic/G8TW5AE9XL2VX9VM
- TikTok is an accepted social network if listed. The application must use the exact page URL. The page must be public and established, in most cases with at least 500 organic followers. Source: https://affiliate-program.amazon.com/help/node/topic/G8TW5AE9XL2VX9VM
- Special Links must include the assigned Associates ID or tag as a URL parameter. Source: https://affiliate-program.amazon.com/help/operating/policies

Price display conflict, needs Gabriella’s decision before any Amazon link is enabled:

Amazon’s Program Policies say a site may show prices and availability only if Amazon serves the link that displays that data, or the Associate obtains the data from Creators API or PA API and follows that license. Source: https://affiliate-program.amazon.com/help/operating/policies

Vyrovant currently shows a static checked price on every product card, including the homepage claim “Verified Prices.” Those prices were checked on retailer pages and are not served by Amazon or PA-API. If a card both links to Amazon and shows a static price, that conflicts with the quoted Amazon rule. PA-API price display also requires a nearby timestamp and Amazon’s price-change disclaimer when data is refreshed less often than hourly. The same policies say the site must not have price tracking or price alerting functionality unless Amazon agrees otherwise.

Also relevant: Amazon’s license says PA-API access and related rules apply when Program Content is used. This prep does not add Amazon links, ASINs, prices from Amazon, or PA-API calls.

Required disclosure:

- Operating Agreement section 5 requires this sentence, clearly and prominently: “As an Amazon Associate I earn from qualifying purchases.” Source: https://affiliate-program.amazon.com/help/operating/agreement
- Amazon’s help page also says each affiliate link needs a clear and conspicuous disclosure near the link, and gives examples such as “(paid link)” or “#ad”. Source: https://affiliate-program.amazon.com/help/node/topic/GHQNZAU6669EZS98

What James must do:

1. Create or use an Amazon account and apply at https://affiliate-program.amazon.com/.
2. List vyrovant.com and, if used, the exact TikTok URL https://www.tiktok.com/@vyrovantofficial.
3. Confirm the site and TikTok page meet Amazon’s original-content, recency, ownership, and follower checks before relying on approval.
4. After approval, provide the real Associates tag. Do not put a placeholder tag on the live site.
5. Complete Amazon’s tax interview before payment. Source: https://affiliate-program.amazon.com/help/node/topic/GYJB2LE2AB473W2L
6. Choose a payment method and provide the required bank, gift-card, or mailing details. Source: https://affiliate-program.amazon.com/help/node/topic/GGD9H76RMDDNEWAE
7. Record a verified ASIN only for a product that actually has an Amazon listing. Do not guess ASINs.
8. Decide, with Gabriella, whether Amazon-linked cards may keep static prices. Until that decision, Amazon stays disabled.

## 2. Newegg Affiliate Program, second priority

Signup page: https://www.newegg.com/promotions/affiliate_program/affiliate.html

Network: Newegg’s own affiliate page says signup is through its partnership with Rakuten Marketing. The same page says a website is required for review, and questions go to affiliatealerts@newegg.com. The exact Rakuten application URL was not readable from the public page during this check because the page returned a bot challenge to a direct download, so this note does not invent that URL. James should use the signup link on Newegg’s affiliate page.

Eligibility stated on that page:

- Free to join.
- Website is reviewed.
- Newegg says it may deny applicants because of state nexus affiliate rules.
- Deep linking to Newegg pages is supported, but the approved tracking-link format is issued after approval and is not implemented here.

Required disclosure: Newegg’s public affiliate page reviewed here does not publish a required disclosure sentence. FTC disclosure still applies once links earn a commission. Best Buy’s publisher terms, cited below, describe the FTC standard; that Best Buy wording is not a Newegg rule.

What James must do:

1. Open https://www.newegg.com/promotions/affiliate_program/affiliate.html and apply through the Rakuten Marketing signup Newegg provides.
2. Provide the website, and any tax and payment details Rakuten or Newegg requests during application. Those account fields were not fully listed on the public Newegg page reviewed here.
3. After approval, provide either the approved tracking-link template or the approved per-product deep links for the two current Newegg products.
4. Do not enable Newegg until those approved links exist.

## 3. Best Buy Publisher Program through Impact, later

Program page: https://www.bestbuy.com/site/misc/best-buy-affiliate-program/pcmcat198500050002.c?id=pcmcat198500050002

Publisher terms: https://www.bestbuy.com/site/best-buy-affiliate-program/affiliate-terms-and-conditions/pcmcat748302046001.c?id=pcmcat748302046001

Network: Best Buy’s Publisher terms say the program is administered through Impact Tech, Inc.

Eligibility and rules from the publisher terms:

- Best Buy may accept or reject the application.
- Publisher properties must be preapproved.
- Links must be the links Best Buy provides through Impact, and publishers may not alter those links unless Impact provides that option.
- Qualifying purchases generally must be shipped to and billed to a U.S. address.
- Commission rates, eligible products, and Return Days are whatever the Impact dashboard shows; they are not restated here as fixed public rates.
- FTC disclosure must be clear and conspicuous on pages where a link occurs, close to the claim, and above the fold. A single sitewide statement or a separate disclosure page is not enough.
- Best Buy says a participating publisher must display a graphic Best Buy provides through Impact.

The separate Best Buy Creator program is aimed at social channels and also uses Impact, according to Best Buy’s Creator FAQ: https://www.bestbuy.com/site/best-buy-affiliate-program/creator-program-faqs/pcmcat1741639882344.c?id=pcmcat1741639882344

What James must do:

1. Start from Best Buy’s affiliate program page and apply to the Publisher Program.
2. Create the Impact publisher account Best Buy’s process requires, and list vyrovant.com.
3. Provide whatever tax, payment, and identity details Impact and Best Buy request. Those fields are collected in the application, not published as a complete checklist on the pages reviewed here.
4. After approval, provide the Impact tracking links or approved deep links for the Best Buy products. Do not rewrite current Best Buy URLs before that.
5. If Best Buy requires its publisher graphic, add only the graphic Best Buy supplies.

## Disclosure wording prepared for review

These strings are in the code and stay hidden unless at least one product link is actually rendered as an affiliate link.

Homepage, top of the page, and again above Featured Gaming Picks and Budget Gaming First:

“Affiliate disclosure: Some product links on this page are affiliate links. If you buy through them, Vyrovant may earn a commission at no extra cost to you.”

When Amazon is the enabled program that produced a link, the same notices also include:

“As an Amazon Associate I earn from qualifying purchases.”

Each affiliate product card also shows: “Affiliate link”

Buying Standards and Terms, enabled state:

“Some product links are affiliate links. If you buy through them, Vyrovant may earn a commission at no extra cost to you.”

Privacy, enabled state:

“When you click an affiliate product link, the retailer or its affiliate network may use cookies or similar tracking to attribute a purchase. Vyrovant does not receive those retailer or network cookies, and this site does not use analytics, advertising trackers, or its own cookies.”

Until a program is approved and a real link is active, the live pages keep the current statement that product links are not affiliate links.

## Tracking

No analytics script, pixel, or new third-party request was added. Attribution, if a program is later enabled, depends on the retailer’s own tag or approved tracking link.
