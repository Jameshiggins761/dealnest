#!/usr/bin/env python3
"""Affiliate default-state and fixture-only enabled-state checks."""
import json
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path("/workspace")
BASE = "http://127.0.0.1:8765/"
products = json.loads((ROOT / "products.json").read_text())
expected = [p["link"] for p in products]
results = []


def record(name, ok, detail=""):
    results.append({"name": name, "result": "pass" if ok else "fail", "detail": detail})
    print(("PASS" if ok else "FAIL"), name, "" if ok else detail)


def shipped_text():
    chunks = []
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts and path.suffix in {".html", ".js", ".json", ".txt", ".xml"}:
            chunks.append(path.read_text(errors="ignore"))
    return "\n".join(chunks)


def main():
    text = shipped_text()
    live_params = []
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts and path.suffix in {".html", ".json"}:
            body = path.read_text(errors="ignore")
            if "?tag=" in body or "amazon.com/dp/" in body:
                live_params.append(str(path))
    record("Shipped pages and config contain no live affiliate tag parameter", not live_params, live_params)
    record("Shipped files contain no test-only tag", "vyrovant-test-tag" not in text)
    record("Default Amazon tag is null", json.loads((ROOT / "affiliate-config.json").read_text())["programs"]["amazon"]["tag"] is None)
    record("All programs disabled by default", all(p["enabled"] is False for p in json.loads((ROOT / "affiliate-config.json").read_text())["programs"].values()))
    record("No product currently records an Amazon ASIN", all("amazonAsin" not in p for p in products))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/local/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        third = []
        page.on("request", lambda req: third.append(req.url) if req.url.startswith("http") and "127.0.0.1" not in req.url and "localhost" not in req.url else None)
        page.goto(BASE, wait_until="networkidle")
        page.wait_for_selector("#productGrid .product")
        hrefs = page.locator("#productGrid .product a.btn").evaluate_all("els => els.map(e => e.getAttribute('href'))")
        # DOM order follows category sort, so compare as sets and also pairwise by product name.
        rendered = page.locator("#productGrid .product").evaluate_all(
            """els => els.map(card => ({
                name: card.querySelector('h3').textContent,
                href: card.querySelector('a.btn').getAttribute('href'),
                rel: card.querySelector('a.btn').getAttribute('rel'),
                target: card.querySelector('a.btn').getAttribute('target'),
                note: !!card.querySelector('.affiliate-note')
            }))"""
        )
        by_name = {p["name"]: p["link"] for p in products}
        mismatches = [row for row in rendered if row["href"] != by_name.get(row["name"])]
        record("All 31 default product links are byte-for-byte unchanged", len(rendered) == 31 and not mismatches, mismatches)
        record("Default links keep rel noopener noreferrer", all(row["rel"] == "noopener noreferrer" and row["target"] == "_blank" for row in rendered))
        record("Default cards show no affiliate-link note", all(not row["note"] for row in rendered))
        visible = page.locator("[data-affiliate-disclosure]:not([hidden]), [data-affiliate-when-on]:not([hidden])").count()
        record("Default homepage hides affiliate disclosures", visible == 0, str(visible))
        record("Default homepage makes no third-party requests", not third, third)
        body = page.inner_text("body")
        record("Default homepage does not claim Amazon association", "As an Amazon Associate" not in body)

        for info in ["privacy.html", "buying-standards.html", "terms.html"]:
            page.goto(BASE + info, wait_until="networkidle")
            shown = page.locator("[data-affiliate-when-on]:not([hidden]), [data-affiliate-disclosure]:not([hidden])").count()
            record(f"Default {info} hides enabled-state affiliate wording", shown == 0, str(shown))
            record(f"Default {info} still says no affiliate links are used today", "No affiliate links are used today" in page.inner_text("body") or info == "privacy.html" and "do not include affiliate tags" in page.inner_text("body"))

        # Enabled-state fixture: intercept config and one product ASIN. Nothing is written to the site.
        fixture_products = json.loads(json.dumps(products))
        fixture_products[0]["amazonAsin"] = "B0TESTASIN"
        # B0TESTASIN is 10 chars. Use a clearly fake ASIN shape only inside the test route.

        def handle(route):
            url = route.request.url
            if url.endswith("affiliate-config.js"):
                route.fulfill(status=200, content_type="application/javascript", body="""
window.VYROVANT_AFFILIATE = {
  programs: {
    amazon: { enabled: true, tag: "vyrovant-test-tag" },
    newegg: { enabled: false, trackingTemplate: null },
    bestbuy: { enabled: false, trackingTemplate: null }
  }
};
""")
            elif url.endswith("products.json"):
                route.fulfill(status=200, content_type="application/json", body=json.dumps(fixture_products))
            elif url.endswith("products.js"):
                original = (ROOT / "products.js").read_text()
                patched = original.replace(
                    '"id": "logitech-g321"',
                    '"amazonAsin": "B0TESTASIN", "id": "logitech-g321"',
                    1,
                )
                route.fulfill(status=200, content_type="application/javascript", body=patched)
            else:
                route.continue_()

        enabled = browser.new_page(viewport={"width": 1440, "height": 900})
        enabled.route("**/*", handle)
        enabled.goto(BASE, wait_until="networkidle")
        enabled.wait_for_selector("#productGrid .product")
        card = enabled.locator("#productGrid .product", has_text="Logitech G321")
        href = card.locator("a.btn").get_attribute("href")
        rel = card.locator("a.btn").get_attribute("rel")
        record("Enabled fixture builds amazon.com/dp/ASIN?tag= for a recorded ASIN", href == "https://www.amazon.com/dp/B0TESTASIN?tag=vyrovant-test-tag", href)
        record("Enabled fixture affiliate link uses rel sponsored noopener", rel == "sponsored noopener", rel)
        record("Enabled fixture shows affiliate disclosure", enabled.locator("[data-affiliate-disclosure]").first.is_visible())
        record("Enabled fixture shows Amazon required sentence", "As an Amazon Associate I earn from qualifying purchases." in enabled.inner_text("body"))
        other = enabled.locator("#productGrid .product", has_text="ROG Xbox Ally X").locator("a.btn")
        record("Enabled fixture leaves products without an ASIN on the original URL", other.get_attribute("href") == next(p["link"] for p in products if p["id"] == "rog-xbox-ally-x"))
        record("Enabled fixture leaves non-affiliate rel unchanged", other.get_attribute("rel") == "noopener noreferrer")
        browser.close()

    out = Path("/opt/cursor/artifacts/affiliate-tests.json")
    payload = {"pass": sum(r["result"] == "pass" for r in results), "fail": sum(r["result"] == "fail" for r in results), "total": len(results), "checks": results}
    out.write_text(json.dumps(payload, indent=2))
    print("TOTAL", payload["pass"], "/", payload["total"], "fails", payload["fail"])
    if payload["fail"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
