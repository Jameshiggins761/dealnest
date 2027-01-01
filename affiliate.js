(function () {
  const AMAZON_SENTENCE = "As an Amazon Associate I earn from qualifying purchases.";
  const ALLOWLIST = {
    amazon: ["amazon.com"],
    newegg: ["newegg.com", "click.linksynergy.com"],
    bestbuy: ["bestbuy.com", "sjv.io"]
  };

  function config() {
    return window.VYROVANT_AFFILIATE && window.VYROVANT_AFFILIATE.programs
      ? window.VYROVANT_AFFILIATE.programs
      : null;
  }

  function programReady(name) {
    const programs = config();
    const program = programs && programs[name];
    if (!program || program.enabled !== true) return false;
    if (name === "amazon") return typeof program.tag === "string" && /^[A-Za-z0-9-]+$/.test(program.tag.trim());
    return true;
  }

  function anyProgramEnabled() {
    return programReady("amazon") || programReady("newegg") || programReady("bestbuy");
  }

  function hostAllowed(hostname, roots) {
    const host = String(hostname || "").toLowerCase();
    return roots.some(function (root) {
      return host === root || host.endsWith("." + root);
    });
  }

  function allowedAffiliateUrl(value, program) {
    if (typeof value !== "string" || !value) return "";
    let parsed;
    try {
      parsed = new URL(value);
    } catch (err) {
      return "";
    }
    if (parsed.protocol !== "https:") return "";
    if (parsed.username || parsed.password) return "";
    if (!hostAllowed(parsed.hostname, ALLOWLIST[program] || [])) return "";
    return parsed.href;
  }

  function amazonAsin(product) {
    const asin = product && product.amazonAsin;
    return typeof asin === "string" && /^[A-Z0-9]{10}$/.test(asin) ? asin : "";
  }

  function resolveProductLink(product) {
    const original = product && typeof product.link === "string" ? product.link : "";
    if (!product) return { href: original, affiliate: false, program: null };

    if (programReady("amazon")) {
      const asin = amazonAsin(product);
      if (asin) {
        const tag = window.VYROVANT_AFFILIATE.programs.amazon.tag.trim();
        const href = allowedAffiliateUrl("https://www.amazon.com/dp/" + asin + "?tag=" + encodeURIComponent(tag), "amazon");
        if (href) return { href: href, affiliate: true, program: "amazon" };
      }
    }

    if (programReady("newegg") && product.retailer === "Newegg") {
      const deep = allowedAffiliateUrl(product.neweggAffiliateUrl, "newegg");
      if (deep) return { href: deep, affiliate: true, program: "newegg" };
    }

    if (programReady("bestbuy") && product.retailer === "Best Buy") {
      const deep = allowedAffiliateUrl(product.bestBuyAffiliateUrl, "bestbuy");
      if (deep) return { href: deep, affiliate: true, program: "bestbuy" };
    }

    return { href: original, affiliate: false, program: null };
  }

  function siteUsesAffiliateLinks(products) {
    return Array.isArray(products) && products.some(function (product) {
      return resolveProductLink(product).affiliate;
    });
  }

  function disclosureText() {
    let text = "Affiliate disclosure: Some product links on this page are affiliate links. If you buy through them, Vyrovant may earn a commission at no extra cost to you.";
    if (programReady("amazon")) text += " " + AMAZON_SENTENCE;
    return text;
  }

  function cardDisclosureText(program) {
    let text = "Affiliate link. Vyrovant may earn a commission if you buy through this link.";
    if (program === "amazon") text += " " + AMAZON_SENTENCE;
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
    allowedAffiliateUrl: allowedAffiliateUrl,
    disclosureText: disclosureText,
    cardDisclosureText: cardDisclosureText,
    applyAffiliateDisclosures: applyAffiliateDisclosures,
    amazonSentence: AMAZON_SENTENCE,
    allowlist: ALLOWLIST
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", applyAffiliateDisclosures);
  } else {
    applyAffiliateDisclosures();
  }
})();
