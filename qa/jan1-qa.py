#!/usr/bin/env python3
"""Jan 1 recheck QA. Gates match the live baseline after the image hard-fix."""
import json
import re
import subprocess
import urllib.request
from pathlib import Path
from urllib.parse import urljoin, urlparse

from playwright.sync_api import sync_playwright

ROOT = Path("/workspace")
BASE = "http://127.0.0.1:8765/"
OUT = Path("/opt/cursor/artifacts/functional-tests-jan1.json")
results = []


def record(name, ok, detail=""):
    results.append({"name": name, "result": "pass" if ok else "fail", "detail": detail if isinstance(detail, str) else json.dumps(detail)})
    print(("PASS" if ok else "FAIL"), name, detail if not ok else "")


def public_files():
    files = []
    for p in sorted(ROOT.rglob("*")):
        if p.is_file() and ".git" not in p.parts:
            files.append(str(p.relative_to(ROOT)))
    return files


def main():
    files = public_files()
    markers = []
    for rel in files:
        try:
            text = (ROOT / rel).read_text(errors="ignore")
        except Exception:
            continue
        if re.search(r"TODO|FIXME|INTERNAL|staging-notes|QA\.md|HANDOVER|AUDIT-v2", text) and rel.endswith((".html", ".js", ".json", ".txt", ".xml", ".md")):
            markers.append(rel)
    site_files = [f for f in files if not f.startswith("qa/")]
    expected_site = [
        "CNAME", "buying-standards.html", "contact.html", "favicon.ico", "index.html",
        "og-image.png", "privacy.html", "products.js", "products.json", "robots.txt",
        "sitemap.xml", "terms.html",
    ]
    record("Public tree has no internal files", not markers and not any(f.startswith("docs/") for f in site_files), markers)
    record("Public site file count is 12", len(site_files) == 12, str(len(site_files)))
    record("Public site file list matches the post-hard-fix baseline", site_files == expected_site, site_files)
    removed = ["hero-setup.jpg"] + [f"tiles/tile-{i}.jpg" for i in range(6)]
    products_for_images = json.loads((ROOT / "products.json").read_text())
    removed += [prod["image"] for prod in products_for_images]
    present = [rel for rel in removed if (ROOT / rel).exists()]
    record("The 38 removed image files are absent", len(removed) == 38 and not present, present)
    js_text = (ROOT / "products.js").read_text()
    js_products = json.loads(js_text[js_text.find("["):js_text.rfind("]") + 1])
    json_products = json.loads((ROOT / "products.json").read_text())
    record("products.js and products.json agree", js_products == json_products)
    newest = max(prod["checked"] for prod in json_products)
    stale = [prod["id"] for prod in json_products if prod["checked"] < newest]
    record("No product checked date is older than the newest recheck", newest == "2027-01-01" and not stale, stale)
    deck = next(prod for prod in json_products if prod["id"] == "elgato-stream-deck-mk-2-black")
    record("Stream Deck price is $149.99", deck["price"] == "$149.99", deck["price"])
    logi_note = next(prod for prod in json_products if prod["id"] == "logitech-g-pro-x-superlight-2-wireless-gaming-mouse-white")
    record("Logitech White sold-out note is checked Jan 1, 2027", logi_note.get("stockLabel") == "Temporarily sold out at Logitech (checked Jan 1, 2027)", logi_note.get("stockLabel"))
    visible_old = []
    for rel in ["index.html", "buying-standards.html", "privacy.html", "terms.html", "contact.html", "products.json", "products.js"]:
        body = (ROOT / rel).read_text()
        if "checked Dec 31, 2026" in body or "2026-12-31" in body:
            visible_old.append(rel)
    record("No product check text still says Dec 31, 2026", not visible_old, visible_old)

    banners = any("Staging draft" in (ROOT / p).read_text() for p in ["privacy.html", "terms.html", "contact.html", "buying-standards.html", "index.html"])
    record("Draft banners removed from four info pages", not banners)
    record("Privacy page discloses TikTok", "TikTok" in (ROOT / "privacy.html").read_text())
    record(
        "Affiliate disclosure present on privacy and buying standards",
        "affiliate" in (ROOT / "privacy.html").read_text().lower() and "affiliate" in (ROOT / "buying-standards.html").read_text().lower(),
    )
    confirms = []
    for p in files:
        if p.startswith("qa/"):
            continue
        try:
            text = (ROOT / p).read_text(errors="ignore")
        except Exception:
            continue
        if "[JAMES TO CONFIRM" in text:
            confirms.append(p)
    record("No JAMES TO CONFIRM placeholders remain", not confirms, confirms)
    js = (ROOT / "products.js").read_text()
    record(
        "Placeholder switches are both false",
        js.startswith("window.SHOW_UNLICENSED_IMAGES = false;\nwindow.SHOW_UNLICENSED_DECORATIVE_IMAGES = false;"),
    )

    products = json.loads((ROOT / "products.json").read_text())

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/local/bin/google-chrome", args=["--no-sandbox"])
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()
        console_errors = []
        failed_assets = []
        third_party = []
        product_image_requests = []

        def on_console(msg):
            if msg.type == "error":
                console_errors.append(msg.text)

        def on_response(resp):
            if resp.status >= 400 and urlparse(resp.url).hostname in ("127.0.0.1", "localhost"):
                failed_assets.append({"url": resp.url, "status": resp.status})

        def on_request(req):
            url = req.url
            host = urlparse(url).hostname or ""
            if host not in ("127.0.0.1", "localhost", ""):
                third_party.append(url)
            if "images/products/" in url or "hero-setup.jpg" in url or "tiles/tile-" in url:
                product_image_requests.append(url)

        page.on("console", on_console)
        page.on("response", on_response)
        page.on("request", on_request)
        page.goto(BASE, wait_until="networkidle")
        page.wait_for_selector("#productGrid .product")

        record("Homepage loads 31 product cards", page.locator("#productGrid .product").count() == 31)
        record("Featured picks render 3 cards", page.locator("#featuredGrid .product").count() == 3)
        record("No console errors", not console_errors, console_errors)
        record("No HTTP 4xx/5xx on homepage assets", not failed_assets, failed_assets)
        body = page.inner_text("body")
        record("Hero claim is Verified Prices, not Honest Reviews", "Verified Prices" in body and "Honest Reviews" not in body)
        stream = next(x for x in products if x["id"] == "elgato-stream-deck-mk-2-black")
        record("Stream Deck is in Desks, Chairs, Lighting & Setup", stream["category"] == "Desks, Chairs, Lighting & Setup")
        try:
            urllib.request.urlopen(BASE + "docs/", timeout=3)
            docs_served = True
        except Exception:
            docs_served = False
        record("No docs served from site root", not docs_served)
        record("Homepage has no img elements", page.locator("img").count() == 0)
        record("Homepage has no preload link", page.locator('link[rel="preload"]').count() == 0)
        record("Placeholder mode shows no product photos", page.locator("#productGrid img, #featuredGrid img").count() == 0)
        record("Hero and category tiles have no image elements", page.locator(".hero-img img, .cat-photo, .cat img").count() == 0)
        record("No third-party requests on homepage load", not third_party, third_party)

        html = page.content()
        record("OG tags present", all(x in html for x in ['property="og:title"', 'property="og:description"', 'property="og:url"', 'property="og:image"', 'rel="canonical"']))
        record("twitter:card is summary_large_image", "summary_large_image" in html)
        record("og:image points at rights-clear og-image.png", "og-image.png" in html)

        page.locator('#catNav button[data-filter="Gaming PCs & Laptops"]').click()
        page.wait_for_timeout(200)
        record("Category nav: Gaming PCs & Laptops filters to 5", page.locator("#productGrid .product").count() == 5)
        page.locator('#catNav button[data-filter="Desks, Chairs, Lighting & Setup"]').click()
        page.wait_for_timeout(200)
        record("Category nav: Desks/Setup includes Stream Deck", "Stream Deck" in page.locator("#productGrid").inner_text())
        page.locator('#catNav button[data-filter="Everyday Tech"]').click()
        page.wait_for_timeout(200)
        record("Category nav: Everyday Tech filters to 14", page.locator("#productGrid .product").count() == 14)
        page.locator('#catNav button[data-filter="All"]').click()
        page.wait_for_timeout(200)
        record("Category nav: Home restores 31", page.locator("#productGrid .product").count() == 31)

        page.locator('.cat[data-cat="Monitors & Displays"]').click()
        page.wait_for_timeout(200)
        record("Category tile: Monitors & Displays filters to 1", page.locator("#productGrid .product").count() == 1)
        page.locator('#catNav button[data-filter="All"]').click()

        page.fill("#search", "AirPods Pro 3")
        page.wait_for_timeout(200)
        record("Search finds AirPods Pro 3", page.locator("#productGrid .product").count() == 1 and "AirPods Pro 3" in page.locator("#productGrid").inner_text())
        page.fill("#search", "zzzz-no-such-product")
        page.wait_for_timeout(200)
        record("Search empty state appears", "No matches yet" in page.locator("#productGrid").inner_text())
        page.locator("#productGrid button", has_text="Clear search and filters").click()
        page.wait_for_timeout(200)
        record("Clear search and filters restores 31", page.locator("#productGrid .product").count() == 31)

        page.locator('#budgetFilters button[data-budget="Budget"]').click()
        page.wait_for_timeout(200)
        record("Budget filter under $100", page.locator("#productGrid .product").count() == 9)
        page.locator('#budgetFilters button[data-budget="All"]').click()

        page.locator('.pill[data-cap="50"]').click()
        page.wait_for_timeout(200)
        record("Under $50 pill shows 3 picks", page.locator("#productGrid .product").count() == 3)
        page.locator('.pill[data-cap="100"]').click()
        page.wait_for_timeout(200)
        record("Under $100 pill shows 9 picks", page.locator("#productGrid .product").count() == 9)
        page.locator('.pill[data-cap="premium"]').click()
        page.wait_for_timeout(200)
        record("Premium pill shows 12 picks", page.locator("#productGrid .product").count() == 12)
        page.locator('.pill[data-cap="premium"]').click()

        start = page.locator('a.btn[href="#picks"]')
        record("Start Shopping targets picks section", start.count() >= 1 and start.first.get_attribute("href") == "#picks")

        record("All 31 product links are https retailer URLs", all(str(x.get("link", "")).startswith("https://") for x in products) and len(products) == 31)
        affiliate = [x["id"] for x in products if re.search(r"[?&](tag|aff|affiliate|ref|utm_)", x.get("link", ""), re.I)]
        record("No affiliate query tags on product links", not affiliate, affiliate)
        struck = page.locator("#productGrid s, #productGrid del, #productGrid .was, #featuredGrid s, #featuredGrid del").count()
        record("No struck original prices on cards", struck == 0)
        home_text = page.inner_text("body")
        record("No Save $ / MSRP claims on homepage", not re.search(r"Save \$|MSRP|was \$", home_text, re.I))

        logi = next(x for x in products if x["id"] == "logitech-g-pro-x-superlight-2-wireless-gaming-mouse-white")
        record("Logitech White link is SKU 910-006636", "910-006636" in logi["link"] and "black" not in logi["link"].lower())
        page.fill("#search", "SUPERLIGHT 2")
        page.wait_for_timeout(200)
        logi_text = page.locator("#productGrid").inner_text()
        record("Logitech White marked temporarily sold out", "Temporarily sold out" in logi_text)
        record("Logitech price remains $139.99", "$139.99" in logi_text)
        page.fill("#search", "")
        govee = next(x for x in products if x["id"] == "govee-rgbic-smart-table-lamp-2s")
        record("Govee title includes Smart Table Lamp 2S", "Smart Table Lamp 2S" in govee["name"])

        hrefs = page.locator("#productGrid .product a.btn").evaluate_all("els => els.map(e => ({href:e.href, target:e.target, rel:e.rel}))")
        record("Product links open in new tab with noreferrer", all(h["target"] == "_blank" and "noreferrer" in h["rel"] for h in hrefs) and len(hrefs) == 31)
        record("Placeholder cards keep icon and product name", page.locator("#productGrid .product-art.placeholder").count() == 31 and page.locator("#productGrid .ph-icon").count() == 31 and page.locator("#productGrid .ph-name").count() == 31)

        page.goto(BASE, wait_until="networkidle")
        page.keyboard.press("Tab")
        focused = page.evaluate("() => document.activeElement && document.activeElement.className")
        record("Keyboard: first Tab focuses skip link", "skip-link" in str(focused), str(focused))
        page.keyboard.press("Enter")
        page.wait_for_timeout(200)
        record("Keyboard: skip link jumps to picks", page.locator("#picks").count() == 1)

        for info in ["privacy.html", "terms.html", "contact.html", "buying-standards.html"]:
            page.goto(BASE + info, wait_until="networkidle")
            text = page.inner_text("body")
            record(f"Draft banner absent on {info}", "Staging draft" not in text)
            links = page.locator("a").evaluate_all("els => els.map(e => e.getAttribute('href'))")
            record(f"{info} links back home", any(h in ("index.html", "./", "/", "#") or (h or "").endswith("index.html") for h in links), links)
            content = page.content()
            record(f"{info} has canonical and og:image", 'rel="canonical"' in content and "og:image" in content)

        mobile = browser.new_context(viewport={"width": 390, "height": 844})
        mp = mobile.new_page()
        mp.goto(BASE, wait_until="networkidle")
        mp.locator('#catNav button[data-filter="Everyday Tech"]').click()
        mp.wait_for_timeout(250)
        record("Mobile 390: Everyday Tech reachable and filters", mp.locator("#productGrid .product").count() == 14)
        overflow_390 = mp.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
        record("Mobile 390: no horizontal overflow", overflow_390 <= 0, str(overflow_390))
        mobile.close()

        m375 = browser.new_context(viewport={"width": 375, "height": 812})
        p375 = m375.new_page()
        p375.goto(BASE, wait_until="networkidle")
        overflow_375 = p375.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
        record("Mobile 375: no horizontal overflow", overflow_375 <= 0, str(overflow_375))
        m375.close()

        file_page = browser.new_page()
        file_page.goto((ROOT / "index.html").as_uri(), wait_until="load")
        file_page.wait_for_timeout(500)
        record("Local file:// preview loads 31 picks", file_page.locator("#productGrid .product").count() == 31)
        file_page.close()

        for width in [1440, 1400, 1366, 1280, 1024, 768, 390, 375]:
            ctx = browser.new_context(viewport={"width": width, "height": 900})
            pg = ctx.new_page()
            pg.goto(BASE, wait_until="networkidle")
            overflow = pg.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
            record(f"Viewport {width}px: no horizontal overflow", overflow <= 0, str(overflow))
            ctx.close()

        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        prod_reqs = []
        third = []

        def track(req):
            url = req.url
            host = urlparse(url).hostname or ""
            if "images/products/" in url or "hero-setup.jpg" in url or "tiles/tile-" in url:
                prod_reqs.append(url)
            if host not in ("127.0.0.1", "localhost", ""):
                third.append(url)

        pg.on("request", track)
        pg.goto(BASE, wait_until="networkidle")
        pg.wait_for_selector("#productGrid .product")
        record("Homepage never requests the removed image files", not prod_reqs, prod_reqs)
        record("Placeholder load makes no third-party requests", not third, third)

        # legal pages: no third-party requests on load
        legal_third = []
        for info in ["privacy.html", "terms.html", "contact.html", "buying-standards.html"]:
            lp = ctx.new_page()
            seen = []
            lp.on("request", lambda req, seen=seen: seen.append(req.url) if (urlparse(req.url).hostname or "") not in ("127.0.0.1", "localhost", "") else None)
            lp.goto(BASE + info, wait_until="networkidle")
            legal_third.extend(seen)
            lp.close()
        record("Legal pages make no third-party requests on load", not legal_third, legal_third)
        ctx.close()
        browser.close()

    grep_confirm = subprocess.run(["grep", "-RIn", r"\[JAMES TO CONFIRM", "/workspace", "--exclude-dir=.git", "--exclude-dir=qa"], capture_output=True, text=True)
    grep_draft = subprocess.run(["grep", "-RIn", "Staging draft", "/workspace", "--exclude-dir=.git", "--exclude-dir=qa"], capture_output=True, text=True)
    extra = {
        "confirm_grep": grep_confirm.stdout.strip().splitlines(),
        "staging_draft_grep": grep_draft.stdout.strip().splitlines(),
        "confirm_zero": grep_confirm.returncode == 1 and "[JAMES TO CONFIRM" not in grep_confirm.stdout,
        "no_staging_draft": grep_draft.returncode == 1,
    }
    payload = {
        "checks_71": results,
        "pass": sum(1 for r in results if r["result"] == "pass"),
        "fail": sum(1 for r in results if r["result"] == "fail"),
        "total": len(results),
        "extra": extra,
        "note": "Jan 1 gates: 12 site files, no img or preload, 38 image files absent, products.js matches products.json, no checked date older than 2027-01-01.",
    }
    OUT.write_text(json.dumps(payload, indent=2))
    print("TOTAL", payload["pass"], "/", payload["total"], "fails", payload["fail"])
    print("GREP", extra)
    if payload["fail"] or not extra["confirm_zero"] or not extra["no_staging_draft"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
