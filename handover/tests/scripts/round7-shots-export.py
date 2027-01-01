#!/usr/bin/env python3
import html
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/"
ART = Path("/opt/cursor/artifacts")
ROOT = Path("/workspace")


def html_to_md(raw, title):
    text = raw
    text = re.sub(r"<style[\s\S]*?</style>", "", text, flags=re.I)
    text = re.sub(r"<head[\s\S]*?</head>", "", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</h1>", "\n\n", text, flags=re.I)
    text = re.sub(r"</h2>", "\n\n", text, flags=re.I)
    text = re.sub(r"</p>", "\n\n", text, flags=re.I)
    text = re.sub(r"</li>", "\n", text, flags=re.I)
    text = re.sub(r"<li>", "- ", text, flags=re.I)
    text = re.sub(r"<h1[^>]*>", "# ", text, flags=re.I)
    text = re.sub(r"<h2[^>]*>", "## ", text, flags=re.I)
    def link(m):
        href, label = m.group(1), re.sub("<[^>]+>", "", m.group(2))
        return f"{label} ({href})"
    text = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>', link, text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    return f"# {title}\n\n" + text


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/local/bin/google-chrome", args=["--no-sandbox"])
        for width, height, prefix in [(390, 844, "round7_390"), (375, 812, "round7_375")]:
            ctx = browser.new_context(viewport={"width": width, "height": height})
            page = ctx.new_page()
            page.goto(BASE, wait_until="networkidle")
            page.wait_for_selector("#productGrid .product")
            page.screenshot(path=str(ART / f"{prefix}_top.png"), full_page=False)
            page.evaluate("() => window.scrollTo(0, Math.floor(document.body.scrollHeight * 0.45))")
            page.wait_for_timeout(150)
            page.screenshot(path=str(ART / f"{prefix}_mid.png"), full_page=False)
            page.evaluate("() => window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(150)
            page.screenshot(path=str(ART / f"{prefix}_lower.png"), full_page=False)
            ctx.close()

        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(BASE, wait_until="networkidle")
        page.wait_for_selector("#productGrid .product")
        page.screenshot(path=str(ART / "round7_1440_top.png"), full_page=False)
        ctx.close()

        ctx = browser.new_context(viewport={"width": 390, "height": 844})
        page = ctx.new_page()
        for name in ["privacy", "terms", "contact", "buying-standards"]:
            page.goto(BASE + name + ".html", wait_until="networkidle")
            page.screenshot(path=str(ART / f"round7_{name}_390_full.png"), full_page=True)
        ctx.close()
        browser.close()

    titles = {
        "privacy.html": "Privacy",
        "terms.html": "Terms",
        "contact.html": "Contact",
        "buying-standards.html": "Buying standards",
    }
    for fname, title in titles.items():
        md = html_to_md((ROOT / fname).read_text(), title)
        out = ART / ("terms.md" if fname == "terms.html" else f"round7-{fname.replace('.html', '.md')}")
        out.write_text(md)
        print(out, "chars", len(md))
    print("shots done")


if __name__ == "__main__":
    main()
