"""Scrolls the main page with motion on, at phone and desktop sizes, and reports every point where most of the
screen is empty: one flat band of colour taller than half the screen. The owner never wants to see that.

    python3 tools/check_blank.py            # serves public/ itself
    python3 tools/check_blank.py --shots    # also saves the worst screens to /tmp/blank-*.png

Needs Playwright with Chromium. Ends with "All clear." or a list of scroll positions to look at."""
import asyncio, http.server, io, socketserver, sys, threading, functools, pathlib
from playwright.async_api import async_playwright
from PIL import Image
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
LIMIT = 0.5          # the largest share of the screen one empty band may take
STEP = 0.1           # scroll a tenth of a screen between checks
SIZES = [("phone", 390, 844, True), ("small phone", 375, 667, True), ("desktop", 1440, 900, False), ("laptop", 1280, 720, False)]

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def empty_band(png, vh):
    a = np.asarray(Image.open(io.BytesIO(png)).convert("RGB")).astype(np.int16)
    a = a[:, 4:-4]                                   # ignore the very edges
    flat = (a.max(axis=1) - a.min(axis=1)).max(axis=1) < 14
    best = run = 0
    for f in flat:
        run = run + 1 if f else 0
        best = max(best, run)
    return best / a.shape[0]

async def scan(p, url, name, w, h, mob, shots):
    b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    ctx = await b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, has_touch=mob, device_scale_factor=1)
    pg = await ctx.new_page()
    await pg.goto(url, wait_until="load"); await pg.wait_for_timeout(1200)
    # Fixed buttons and bars sit over everything; leave them out of the count
    await pg.evaluate("""() => { for (const el of document.querySelectorAll('body *')) {
        if (getComputedStyle(el).position === 'fixed') el.style.setProperty('visibility', 'hidden', 'important'); } }""")
    total = await pg.evaluate("document.documentElement.scrollHeight")
    bad, worst = [], (0, 0)
    y = 0
    while y <= total - h:
        await pg.evaluate(f"window.scrollTo(0, {y})"); await pg.wait_for_timeout(450)
        frac = empty_band(await pg.screenshot(type="png"), h)
        if frac > worst[0]: worst = (frac, y)
        if frac > LIMIT:
            bad.append((y, frac))
            if shots: await pg.screenshot(path=f"/tmp/blank-{name.replace(' ', '-')}-{y}.png")
        y += int(h * STEP)
    await b.close()
    return bad, worst

async def main():
    shots = "--shots" in sys.argv
    handler = functools.partial(Quiet, directory=str(ROOT))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as srv:
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"
        problems = 0
        async with async_playwright() as p:
            for name, w, h, mob in SIZES:
                bad, worst = await scan(p, url, name, w, h, mob, shots)
                print(f"{name} {w}x{h}: emptiest screen {worst[0]:.0%} empty, at {worst[1]}px")
                for y, frac in bad:
                    print(f"   at {y}px, {frac:.0%} of the screen is one empty band"); problems += 1
        srv.shutdown()
    print("All clear." if not problems else f"{problems} screens more than {LIMIT:.0%} empty.")

asyncio.run(main())
