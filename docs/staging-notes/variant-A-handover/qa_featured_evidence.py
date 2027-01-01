"""Featured-image QA evidence.

Sandbox Chromium cannot reach external image hosts (ERR_TUNNEL_CONNECTION_FAILED),
so this fulfills ONLY the three featured image requests with the exact bytes
fetched directly from their live URLs (see qa-featured-evidence/direct-fetch.json:
HTTP 200, image/webp) and screenshots the featured section rendering them.
This proves the card markup/CSS renders the real photos; the direct-fetch
record proves the live URLs serve them.
"""
import json, threading, http.server, socketserver, functools, os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{port}/index.html"
fetch = json.load(open(os.path.join(ROOT, "qa-featured-evidence/direct-fetch.json")))
by_url = {e["url"]: os.path.join(ROOT, e["file"]) for e in fetch}

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    def route(r):
        if r.request.url in by_url:
            r.fulfill(status=200, content_type="image/webp",
                      body=open(by_url[r.request.url], "rb").read())
        elif r.request.resource_type == "image" and "127.0.0.1" not in r.request.url:
            r.abort()
        else:
            r.continue_()
    page.route("**/*", route)
    page.goto(URL, wait_until="networkidle")
    page.wait_for_selector("#featuredGrid .product")
    page.evaluate("document.getElementById('featured').scrollIntoView()")
    page.wait_for_function("""() => [...document.querySelectorAll('#featuredGrid .product-art img')]
        .length === 3 && [...document.querySelectorAll('#featuredGrid .product-art img')]
        .every(i => i.complete && i.naturalWidth > 0)""", timeout=15000)
    page.wait_for_timeout(600)
    info = page.evaluate("""() => [...document.querySelectorAll('#featuredGrid .product')].map(c => {
        const img = c.querySelector('.product-art img');
        const r = img.getBoundingClientRect();
        return {name: c.querySelector('h3').textContent, complete: img.complete,
                naturalWidth: img.naturalWidth, naturalHeight: img.naturalHeight,
                renderedWidth: Math.round(r.width), renderedHeight: Math.round(r.height)};})""")
    os.makedirs(os.path.join(ROOT, "qa-screenshots-nav1280"), exist_ok=True)
    page.screenshot(path=os.path.join(ROOT, "qa-screenshots-nav1280/desktop-1280-featured-images-loaded.png"))
    browser.close()

json.dump(info, open(os.path.join(ROOT, "qa-featured-evidence/rendered.json"), "w"), indent=1)
print(json.dumps(info, indent=1))
