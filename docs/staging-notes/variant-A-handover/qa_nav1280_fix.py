import json, threading, http.server, socketserver, functools, os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{port}/index.html"
OUT = os.path.join(ROOT, "qa-screenshots-nav1280")
os.makedirs(OUT, exist_ok=True)
results = {}

NAV_JS = """() => {
  const nav = document.getElementById('catNav');
  const btns = [...nav.querySelectorAll('button')].map(b => {
    const r = b.getBoundingClientRect();
    return {label: b.textContent.trim(), left: Math.round(r.left),
            right: Math.round(r.right), top: Math.round(r.top),
            bottom: Math.round(r.bottom),
            inViewport: r.left >= 0 && r.right <= innerWidth && r.top >= 0};
  });
  return {innerWidth, navClientWidth: nav.clientWidth,
          navScrollWidth: nav.scrollWidth,
          navOverflowX: getComputedStyle(nav).overflowX,
          rows: [...new Set(btns.map(b => b.top))].length,
          buttons: btns,
          docOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          cards: document.querySelectorAll('#productGrid .product').length,
          featured: document.querySelectorAll('#featuredGrid .product').length,
          count: document.getElementById('count').textContent};
}"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, w, h in [("desktop-1280",1280,900),("desktop-1440",1440,1000),
                       ("desktop-1024",1024,800),("tablet-768",768,900),
                       ("mobile-390",390,844),("mobile-375",375,812)]:
        page = browser.new_page(viewport={"width":w,"height":h})
        errors, failed = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: failed.append(r.url[:120]+" :: "+str(r.failure)))
        page.goto(URL, wait_until="networkidle")
        page.wait_for_selector("#productGrid .product")
        page.wait_for_timeout(500)
        data = page.evaluate(NAV_JS)
        data["errors"] = errors
        if name == "desktop-1280":
            # Keyboard: Tab from top of page until Everyday Tech is focused
            page.evaluate("window.scrollTo(0,0); document.body.focus()")
            tabbed = []
            for _ in range(15):
                page.keyboard.press("Tab")
                page.wait_for_timeout(120)
                cur = page.evaluate("""() => {const a=document.activeElement;
                  const r=a.getBoundingClientRect();
                  return {label:(a.textContent||a.getAttribute('aria-label')||a.tagName).trim(),
                          inNav: !!a.closest('#catNav'),
                          left:Math.round(r.left), right:Math.round(r.right),
                          outline: getComputedStyle(a).outlineStyle};}""")
                tabbed.append(cur)
                if "Everyday Tech" in cur["label"]:
                    break
            data["keyboardTabPath"] = tabbed
            # Activate Everyday Tech with Enter (keyboard)
            page.keyboard.press("Enter")
            page.wait_for_timeout(800)
            data["afterKeyboardEnter"] = page.evaluate("""() => ({
              everydayPressed: document.querySelector('#catNav button[data-filter="Everyday Tech"]').getAttribute('aria-pressed'),
              count: document.getElementById('count').textContent})""")
            # Reset via pointer click on Home, then pointer-click Everyday Tech
            page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(400)
            page.click('#catNav button[data-filter="Home"]' if False else '#catNav button[data-filter="All"]')
            page.wait_for_timeout(400)
            page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(400)
            page.click('#catNav button[data-filter="Everyday Tech"]')
            page.wait_for_timeout(800)
            data["afterPointerClick"] = page.evaluate("""() => ({
              everydayPressed: document.querySelector('#catNav button[data-filter="Everyday Tech"]').getAttribute('aria-pressed'),
              count: document.getElementById('count').textContent})""")
            page.evaluate("window.scrollTo(0,0)")
            page.click('#catNav button[data-filter="All"]')
            page.wait_for_timeout(500)
            page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(400)
            page.screenshot(path=f"{OUT}/desktop-1280-top.png")
            # Featured images: scroll into view, wait for load, inspect
            page.evaluate("document.getElementById('featured').scrollIntoView()")
            try:
                page.wait_for_function("""() => [...document.querySelectorAll('#featuredGrid .product-art img')]
                  .every(i => i.complete && i.naturalWidth > 0)""", timeout=15000)
            except Exception as e:
                data["featuredWaitError"] = str(e)[:200]
            page.wait_for_timeout(800)
            data["featuredImages"] = page.evaluate("""() => [...document.querySelectorAll('#featuredGrid .product')].map(c => {
              const img = c.querySelector('.product-art img');
              return {name: c.querySelector('h3').textContent,
                      hasImg: !!img,
                      complete: img ? img.complete : null,
                      naturalWidth: img ? img.naturalWidth : null,
                      naturalHeight: img ? img.naturalHeight : null,
                      src: img ? img.src : null};})""")
            data["failedRequests"] = failed
            page.screenshot(path=f"{OUT}/desktop-1280-featured.png")
            # Touch tap at 1280 (touch-enabled context)
            tctx = browser.new_context(viewport={"width":1280,"height":900},
                                       has_touch=True, is_mobile=False)
            tpage = tctx.new_page()
            tpage.goto(URL, wait_until="networkidle")
            tpage.wait_for_selector("#productGrid .product")
            box = tpage.evaluate("""() => {const b=document.querySelector('#catNav button[data-filter="Everyday Tech"]');
              const r=b.getBoundingClientRect(); return {x:r.left+r.width/2, y:r.top+r.height/2};}""")
            tpage.touchscreen.tap(box["x"], box["y"])
            tpage.wait_for_timeout(800)
            data["afterTouchTap"] = tpage.evaluate("""() => ({
              everydayPressed: document.querySelector('#catNav button[data-filter="Everyday Tech"]').getAttribute('aria-pressed'),
              count: document.getElementById('count').textContent})""")
            tctx.close()
        if name == "desktop-1440":
            page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(300)
            page.screenshot(path=f"{OUT}/desktop-1440-top.png")
        results[name] = data
        page.close()
    browser.close()

with open(os.path.join(ROOT, "qa-results-nav1280.json"), "w") as f:
    json.dump(results, f, indent=1)
print(json.dumps(results, indent=1))
