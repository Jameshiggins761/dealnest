import json, threading, http.server, socketserver, functools, os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{port}/index.html"
OUT = os.path.join(ROOT, "qa-screenshots")
os.makedirs(OUT, exist_ok=True)
results = {}

# Featured retailer image hosts are unreachable from this sandbox browser
# (ERR_TUNNEL_CONNECTION_FAILED), so the three featured images were fetched
# directly from their retailer URLs (HTTP 200, image/webp) and are fulfilled
# from those exact bytes here purely to prove the cards render them.
FEATURED = {
    "7e63fd04-895a-4b1c-8860-3c2cbee16a53": "/tmp/vyrovant-featured/8bitdo-ultimate-2c.webp",
    "arctis_nova_7_wl_gen_2_black_pdp_img_buy_01": "/tmp/vyrovant-featured/steelseries-arctis-nova-7-wireless-gen-2-black.webp",
    "27182557-0bb6-4846-818c-30253915c52c": "/tmp/vyrovant-featured/hyperx-omen-27-oled.webp",
}

def route_handler(route):
    for key, path in FEATURED.items():
        if key in route.request.url:
            route.fulfill(status=200, content_type="image/webp",
                          body=open(path, "rb").read())
            return
    if route.request.resource_type == "image" and "127.0.0.1" not in route.request.url:
        route.abort()
        return
    route.continue_()

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, w, h in [("desktop-1440",1440,1000),("desktop-1280",1280,900),
                       ("mobile-390",390,844),("mobile-375",375,812)]:
        page = browser.new_page(viewport={"width":w,"height":h})
        page.route("**/*", route_handler)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(URL, wait_until="networkidle")
        page.wait_for_selector("#productGrid .product")
        page.wait_for_timeout(800)
        data = page.evaluate("""() => {
          const de = document.documentElement;
          const nav = document.getElementById('catNav');
          const more = document.getElementById('catNavMore');
          const mr = more.getBoundingClientRect();
          return {
            overflow: de.scrollWidth - de.clientWidth,
            bodyOverflow: document.body.scrollWidth - de.clientWidth,
            cards: document.querySelectorAll('#productGrid .product').length,
            featured: document.querySelectorAll('#featuredGrid .product').length,
            featuredImages: [...document.querySelectorAll('#featuredGrid .product')].map(c => {
              const img = c.querySelector('img');
              return {name: c.querySelector('h3').textContent,
                      loaded: !!img && img.complete && img.naturalWidth > 0,
                      naturalWidth: img ? img.naturalWidth : 0,
                      naturalHeight: img ? img.naturalHeight : 0};
            }),
            tiles: document.querySelectorAll('.cat').length,
            count: document.getElementById('count').textContent,
            navButtons: nav.querySelectorAll('button').length,
            navClientWidth: nav.clientWidth,
            navScrollWidth: nav.scrollWidth,
            navScrollLeft: nav.scrollLeft,
            moreVisible: getComputedStyle(more).display !== 'none' && mr.width > 0,
            moreLabel: more.getAttribute('aria-label'),
            draftBanners: null,
          };
        }""")
        if name == "desktop-1280":
            # Click the chevron until the last category is fully clear of it.
            clicks = []
            for _ in range(4):
                before = page.evaluate("document.getElementById('catNav').scrollLeft")
                page.click("#catNavMore")
                page.wait_for_timeout(700)
                state = page.evaluate("""() => {
                  const nav = document.getElementById('catNav');
                  const last = nav.querySelectorAll('button')[6];
                  const nr = nav.getBoundingClientRect(), br = last.getBoundingClientRect();
                  const more = document.getElementById('catNavMore');
                  return {scrollLeft: Math.round(nav.scrollLeft),
                          maxScroll: nav.scrollWidth - nav.clientWidth,
                          lastLabel: last.textContent.trim(),
                          lastRightFromNavLeft: Math.round(br.right - nr.left),
                          navWidth: Math.round(nr.width),
                          lastFullyClearOfCue: br.right <= nr.right - 56,
                          moreText: more.textContent,
                          moreLabel: more.getAttribute('aria-label')};
                }""")
                clicks.append({"before": round(before), **state})
                if state["lastFullyClearOfCue"]:
                    break
            data["chevronClicks"] = clicks
            page.screenshot(path=f"{OUT}/desktop-1280-nav-scrolled.png")
            # Reset to start for the fresh top screenshot.
            page.evaluate("document.getElementById('catNav').scrollTo({left:0,behavior:'instant'})")
            page.wait_for_timeout(400)
        data["errors"] = errors
        page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(300)
        page.screenshot(path=f"{OUT}/{name}-top.png")
        page.evaluate("document.getElementById('categories').scrollIntoView()")
        page.wait_for_timeout(400)
        page.screenshot(path=f"{OUT}/{name}-mid.png")
        if name == "desktop-1280":
            page.evaluate("document.getElementById('featured').scrollIntoView()")
            page.wait_for_timeout(600)
            page.screenshot(path=f"{OUT}/desktop-1280-featured.png")
        results[name] = data
        page.close()
    # Draft banners on the four info pages.
    banners = {}
    for slug in ["privacy", "terms", "contact", "buying-standards"]:
        page = browser.new_page(viewport={"width":390,"height":844})
        page.goto(f"http://127.0.0.1:{port}/{slug}.html", wait_until="load")
        banners[slug] = "Staging draft for review" in page.content()
        page.close()
    results["draftBanners"] = banners
    browser.close()

with open(os.path.join(ROOT, "qa-results.json"), "w") as f:
    json.dump(results, f, indent=1)
print(json.dumps(results, indent=1))
