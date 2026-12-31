# DealNest starter website

## Preview
Open `index.html` in a modern browser. It is a responsive, static website with category filters and search.

## Important before publishing
- The current product cards are buying-guide placeholders, not live products or verified deals.
- Do not add made-up prices, discounts, ratings, stock claims, or retailer links.
- Replace the contact email in `index.html`.
- Add real product recommendations only after checking the exact model, current price, retailer, return policy, and warranty.
- Add your approved affiliate URLs to the appropriate product cards. Clearly disclose affiliate relationships near affiliate links and on the site.
- Apply to affiliate programs directly and follow their current terms. Approval is not guaranteed.
- A domain and hosting account are optional for a first preview, but required to publish a public custom-domain site.

## Free publishing options
You can publish a static site using a free hosting tier such as GitHub Pages or Cloudflare Pages. You will need to create and control the account, then upload the contents of this folder. Check each provider's current terms and limits.

## Editing product cards
The `products` array is near the bottom of `index.html`. Each entry has:
- `category`
- `icon`
- `name`
- `label`
- `price`
- `description`
- `link`

For now, `link` points to a buying guide section. Do not use a retailer or affiliate link until it has been verified and is yours to use.
