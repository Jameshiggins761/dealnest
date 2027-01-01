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

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, w, h in [("desktop-1440",1440,1000),("desktop-1280",1280,900),
                       ("mobile-390",390,844),("mobile-375",375,812)]:
        page = browser.new_page(viewport={"width":w,"height":h})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(URL, wait_until="networkidle")
        page.wait_for_selector("#productGrid .product")
        page.wait_for_timeout(600)
        data = page.evaluate("""() => {
          const de = document.documentElement;
          const nav = document.getElementById('catNav');
          const checks = [...document.querySelectorAll('.hero .checks .check')]
            .map(el => { const r = el.getBoundingClientRect();
              return {text: el.textContent.trim(), top: Math.round(r.top),
                      left: Math.round(r.left), right: Math.round(r.right)}; });
          return {
            overflow: de.scrollWidth - de.clientWidth,
            bodyOverflow: document.body.scrollWidth - de.clientWidth,
            cards: document.querySelectorAll('#productGrid .product').length,
            featured: document.querySelectorAll('#featuredGrid .product').length,
            tiles: document.querySelectorAll('.cat').length,
            count: document.getElementById('count').textContent,
            navButtons: nav.querySelectorAll('button').length,
            navClientWidth: nav.clientWidth,
            navScrollWidth: nav.scrollWidth,
            checks,
          };
        }""")
        # Every nav category must be reachable fully inside the nav viewport
        reachable = page.evaluate("""() => {
          const nav = document.getElementById('catNav');
          const out = [];
          for (const btn of nav.querySelectorAll('button')) {
            btn.scrollIntoView({block:'nearest', inline:'start'});
            const nr = nav.getBoundingClientRect(), br = btn.getBoundingClientRect();
            out.push({label: btn.textContent.trim(),
                      fullyVisible: br.left >= nr.left - 1 && br.right <= nr.right - 51,
                      left: Math.round(br.left - nr.left), right: Math.round(br.right - nr.left),
                      navWidth: Math.round(nr.width)});
          }
          nav.scrollLeft = 0;
          return out;
        }""")
        data["navReachable"] = reachable
        data["errors"] = errors
        page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(300)
        page.screenshot(path=f"{OUT}/{name}-top.png")
        page.evaluate("document.getElementById('categories').scrollIntoView()")
        page.wait_for_timeout(400)
        page.screenshot(path=f"{OUT}/{name}-mid.png")
        results[name] = data
        page.close()
    browser.close()

with open(os.path.join(ROOT, "qa-results.json"), "w") as f:
    json.dump(results, f, indent=1)
print(json.dumps(results, indent=1))
