#!/usr/bin/env python3
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path("/workspace")
BASE = "http://127.0.0.1:8765/"
products = json.loads((ROOT / "products.json").read_text())
results = []


def record(name, ok, detail=""):
    results.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS" if ok else "FAIL"), name, "" if ok else detail)


def main():
    files = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
    record("Public tree file count is 53", len(files) == 53, str(len(files)))
    cfg = json.loads((ROOT / "affiliate-config.json").read_text())
    record("All programs disabled with null credentials", all(p["enabled"] is False for p in cfg["programs"].values()) and cfg["programs"]["amazon"]["tag"] is None and cfg["programs"]["newegg"]["trackingTemplate"] is None and cfg["programs"]["bestbuy"]["trackingTemplate"] is None)

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/local/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(BASE, wait_until="networkidle")
        page.wait_for_selector("#productGrid .product")
        rendered = page.locator("#productGrid .product").evaluate_all(
            """els => els.map(card => ({
                name: card.querySelector('h3').textContent,
                href: card.querySelector('a.btn').getAttribute('href'),
                price: card.querySelector('.price').textContent,
                note: card.querySelector('.affiliate-note') ? card.querySelector('.affiliate-note').textContent : ''
            }))"""
        )
        by_name = {item["name"]: item for item in products}
        record("Default 31 links unchanged", len(rendered) == 31 and all(row["href"] == by_name[row["name"]]["link"] for row in rendered))
        record("Default cards still show stored prices", all(row["price"] == by_name[row["name"]]["price"] for row in rendered))
        record("Default cards have no affiliate disclosure", all(not row["note"] for row in rendered))
        record("Default page still shows Verified Prices", page.locator("[data-verified-prices]").first.is_visible())

        malicious = page.evaluate(
            """() => {
              const api = window.VyrovantAffiliate;
              const samples = {
                javascript: 'javascript:alert(1)',
                http: 'http://www.amazon.com/dp/B0TESTASIN',
                lookalike: 'https://amazon.com.evil.example/dp/B0TESTASIN',
                userinfo: 'https://www.amazon.com@evil.example/dp/B0TESTASIN',
                userinfo2: 'https://evil.example\\\\@www.amazon.com/dp/B0TESTASIN',
                subdomainTrick: 'https://www.amazon.com.attacker.test/dp/B0TESTASIN',
                suffixTrick: 'https://notamazon.com/dp/B0TESTASIN',
                neweggLookalike: 'https://newegg.com.evil.example/p/1',
                bestbuyHttp: 'http://www.bestbuy.com/product/x',
                rakutenOk: 'https://click.linksynergy.com/deeplink?id=test',
                impactOk: 'https://bestbuy.sjv.io/c/1/2/3',
                amazonOk: 'https://www.amazon.com/dp/B0TESTASIN?tag=vyrovant-test-tag'
              };
              const out = {};
              for (const [k,v] of Object.entries(samples)) {
                out[k] = {
                  amazon: api.allowedAffiliateUrl(v, 'amazon'),
                  newegg: api.allowedAffiliateUrl(v, 'newegg'),
                  bestbuy: api.allowedAffiliateUrl(v, 'bestbuy')
                };
              }
              return out;
            }"""
        )
        record("Reject javascript affiliate URL", malicious["javascript"]["amazon"] == "")
        record("Reject http affiliate URL", malicious["http"]["amazon"] == "")
        record("Reject lookalike amazon.com.evil.example", malicious["lookalike"]["amazon"] == "")
        record("Reject userinfo host trick", malicious["userinfo"]["amazon"] == "")
        record("Reject subdomain trick amazon.com.attacker.test", malicious["subdomainTrick"]["amazon"] == "")
        record("Reject notamazon.com", malicious["suffixTrick"]["amazon"] == "")
        record("Reject Newegg lookalike domain", malicious["neweggLookalike"]["newegg"] == "")
        record("Reject Best Buy http URL", malicious["bestbuyHttp"]["bestbuy"] == "")
        record("Allow documented Rakuten host click.linksynergy.com", malicious["rakutenOk"]["newegg"].startswith("https://click.linksynergy.com/"))
        record("Allow documented Impact host sjv.io", malicious["impactOk"]["bestbuy"].startswith("https://bestbuy.sjv.io/"))
        record("Allow https www.amazon.com", malicious["amazonOk"]["amazon"].startswith("https://www.amazon.com/"))

        fixture = json.loads(json.dumps(products))
        fixture[0]["amazonAsin"] = "B0TESTASIN"
        fixture[0]["neweggAffiliateUrl"] = "javascript:alert(1)"

        def handle(route):
            url = route.request.url
            if url.endswith("affiliate-config.js"):
                route.fulfill(status=200, content_type="application/javascript", body="""
window.VYROVANT_AFFILIATE = {programs:{
  amazon:{enabled:true, tag:'vyrovant-test-tag'},
  newegg:{enabled:true, trackingTemplate:null},
  bestbuy:{enabled:false, trackingTemplate:null}
}};""")
            elif url.endswith("products.json"):
                route.fulfill(status=200, content_type="application/json", body=json.dumps(fixture))
            elif url.endswith("products.js"):
                original = (ROOT / "products.js").read_text()
                patched = original.replace('"id": "logitech-g321"', '"amazonAsin": "B0TESTASIN", "id": "logitech-g321"', 1)
                route.fulfill(status=200, content_type="application/javascript", body=patched)
            else:
                route.continue_()

        enabled = browser.new_page(viewport={"width": 390, "height": 844})
        enabled.route("**/*", handle)
        enabled.goto(BASE, wait_until="networkidle")
        enabled.wait_for_selector("#productGrid .product")
        card = enabled.locator("#productGrid .product", has_text="Logitech G321")
        record("Amazon affiliate card hides static price", card.locator(".price").inner_text() == "See current price on Amazon")
        record("Amazon affiliate card does not show the stored dollar price", "$59.99" not in card.inner_text())
        note = card.locator(".affiliate-note")
        record("Affiliate disclosure is adjacent and visible on the card", note.is_visible() and "Affiliate link" in note.inner_text() and "As an Amazon Associate I earn from qualifying purchases." in note.inner_text())
        record("Affiliate disclosure is not hover-only", note.evaluate("el => getComputedStyle(el).display !== 'none' && getComputedStyle(el).visibility !== 'hidden' && Number(getComputedStyle(el).opacity) === 1"))
        contrast = note.evaluate("""el => {
          const s = getComputedStyle(el);
          return {color: s.color, size: s.fontSize};
        }""")
        record("Affiliate disclosure uses readable light text", contrast["color"] in ("rgb(238, 242, 255)", "rgb(238, 242, 255)"), contrast)
        record("Verified Prices claim is suppressed when an Amazon affiliate card is shown", enabled.locator("[data-verified-prices]").first.is_hidden())
        other = enabled.locator("#productGrid .product", has_text="ROG Xbox Ally X")
        record("Non-Amazon card keeps its stored price", "$999.99" in other.inner_text())
        record("Malicious Newegg deep link falls back to the original retailer URL", enabled.locator("#productGrid .product", has_text="Logitech G321").locator("a.btn").get_attribute("href").startswith("https://www.amazon.com/"))
        browser.close()

    payload = {"pass": sum(r["ok"] for r in results), "fail": sum(not r["ok"] for r in results), "total": len(results), "checks": results}
    Path("/opt/cursor/artifacts/affiliate-safety-tests.json").write_text(json.dumps(payload, indent=2))
    print("TOTAL", payload["pass"], "/", payload["total"], "fails", payload["fail"])
    if payload["fail"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
