#!/usr/bin/env python3
import json
import re
import urllib.request
from pathlib import Path
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/"
ROOT = Path("/workspace")
AXE = Path("/tmp/vyrovant-audit/node_modules/axe-core/axe.min.js").read_text()
PAGES = ["index.html", "privacy.html", "terms.html", "contact.html", "buying-standards.html"]


def fetch(url):
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            return r.status
    except Exception as e:
        return getattr(e, "code", "error")


def main():
    axe_results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/local/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        for name in PAGES:
            page.goto(BASE + ("" if name == "index.html" else name), wait_until="networkidle")
            if name == "index.html":
                page.wait_for_selector("#productGrid .product")
            page.add_script_tag(content=AXE)
            result = page.evaluate("async () => await axe.run()")
            axe_results[name] = [
                {"id": v["id"], "impact": v["impact"], "help": v["help"], "nodes": len(v["nodes"])}
                for v in result["violations"]
            ]
        browser.close()
    Path("/opt/cursor/artifacts/axe-results-round7.json").write_text(json.dumps(axe_results, indent=2))
    print("AXE", {k: len(v) for k, v in axe_results.items()})

    internal_fails = []
    for name in PAGES + ["robots.txt", "sitemap.xml", "products.json", "products.js", "og-image.png", "favicon.ico"]:
        status = fetch(BASE if name == "index.html" else BASE + name)
        if status != 200:
            internal_fails.append({"url": name, "status": status})

    hrefs = set()
    for name in PAGES:
        html = (ROOT / name).read_text()
        for href in re.findall(r'''(?:href|src)=["']([^"']+)["']''', html):
            hrefs.add((name, href))
    for name, href in sorted(hrefs):
        if href.startswith(("mailto:", "https://", "http://", "data:")):
            if href.startswith("http://"):
                internal_fails.append({"from": name, "href": href, "note": "non-https"})
            continue
        if href.startswith("#"):
            html = (ROOT / name).read_text()
            anchor = href[1:]
            if anchor and f'id="{anchor}"' not in html:
                internal_fails.append({"from": name, "href": href, "note": "missing anchor"})
            continue
        path = href.split("#")[0]
        status = fetch(urljoin(BASE, path))
        if status != 200:
            internal_fails.append({"from": name, "href": href, "status": status})

    Path("/opt/cursor/artifacts/link-check-round7.json").write_text(json.dumps({"internal_fails": internal_fails}, indent=2))
    print("INTERNAL FAILS", internal_fails)


if __name__ == "__main__":
    main()
