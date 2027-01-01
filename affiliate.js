(function () {
  const AMAZON_SENTENCE = "As an Amazon Associate I earn from qualifying purchases.";

  function config() {
    return window.VYROVANT_AFFILIATE && window.VYROVANT_AFFILIATE.programs
      ? window.VYROVANT_AFFILIATE.programs
      : null;
  }

  function programReady(name) {
    const programs = config();
    const program = programs && programs[name];
    if (!program || program.enabled !== true) return false;
    if (name === "amazon") return typeof program.tag === "string" && program.tag.trim() !== "";
    // Newegg and Best Buy stay inert until an approved tracking template or
    // per-product deep link is supplied. The public link format is not guessed.
    return true;
  }

  function anyProgramEnabled() {
    return programReady("amazon") || programReady("newegg") || programReady("bestbuy");
  }

  function siteUsesAffiliateLinks(products) {
    return Array.isArray(products) && products.some(function (product) {
      return resolveProductLink(product).affiliate;
    });
  }

  function amazonAsin(product) {
    const asin = product && product.amazonAsin;
    return typeof asin === "string" && /^[A-Z0-9]{10}$/.test(asin) ? asin : "";
  }

  function approvedDeepLink(value) {
    return typeof value === "string" && value.startsWith("https://") ? value : "";
  }

  function resolveProductLink(product) {
    const original = product && typeof product.link === "string" ? product.link : "";
    if (!product) return { href: original, affiliate: false };

    if (programReady("amazon")) {
      const asin = amazonAsin(product);
      if (asin) {
        const tag = window.VYROVANT_AFFILIATE.programs.amazon.tag.trim();
        return {
          href: "https://www.amazon.com/dp/" + asin + "?tag=" + encodeURIComponent(tag),
          affiliate: true
        };
      }
    }

    if (programReady("newegg") && product.retailer === "Newegg") {
      const deep = approvedDeepLink(product.neweggAffiliateUrl);
      if (deep) return { href: deep, affiliate: true };
    }

    if (programReady("bestbuy") && product.retailer === "Best Buy") {
      const deep = approvedDeepLink(product.bestBuyAffiliateUrl);
      if (deep) return { href: deep, affiliate: true };
    }

    return { href: original, affiliate: false };
  }

  function disclosureText() {
    let text = "Affiliate disclosure: Some product links on this page are affiliate links. If you buy through them, Vyrovant may earn a commission at no extra cost to you.";
    if (programReady("amazon")) text += " " + AMAZON_SENTENCE;
    return text;
  }

  function applyAffiliateDisclosures(products) {
    const list = Array.isArray(products) ? products : (Array.isArray(window.VYROVANT_PRODUCTS) ? window.VYROVANT_PRODUCTS : []);
    const on = siteUsesAffiliateLinks(list);
    document.querySelectorAll("[data-affiliate-disclosure]").forEach(function (el) {
      el.hidden = !on;
      if (on && el.hasAttribute("data-affiliate-disclosure-text")) {
        el.textContent = disclosureText();
      }
    });
    document.querySelectorAll("[data-affiliate-when-on]").forEach(function (el) {
      el.hidden = !on;
    });
    document.querySelectorAll("[data-affiliate-when-off]").forEach(function (el) {
      el.hidden = on;
    });
    document.querySelectorAll("[data-affiliate-amazon-sentence]").forEach(function (el) {
      el.hidden = !(on && programReady("amazon"));
      if (!el.hidden) el.textContent = AMAZON_SENTENCE;
    });
  }

  window.VyrovantAffiliate = {
    anyProgramEnabled: anyProgramEnabled,
    programReady: programReady,
    siteUsesAffiliateLinks: siteUsesAffiliateLinks,
    resolveProductLink: resolveProductLink,
    disclosureText: disclosureText,
    applyAffiliateDisclosures: applyAffiliateDisclosures,
    amazonSentence: AMAZON_SENTENCE
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", applyAffiliateDisclosures);
  } else {
    applyAffiliateDisclosures();
  }
})();
