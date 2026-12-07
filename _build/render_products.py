"""Renders the 3D product pictures to assets/img/p/<slug>.webp (run after changing catalog.py)."""
import asyncio, base64, io, json, os, sys, subprocess, time
sys.path.insert(0, os.path.dirname(__file__))
from catalog import PRODUCTS
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'img', 'p'); os.makedirs(OUT, exist_ok=True)
EXTRA = [('hero-fabrication', ('fabrication', {}, {'ry': -0.6, 'rx': 0.35}))]
async def main(only=None):
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8799'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
            pg = await b.new_page(viewport={'width': 1400, 'height': 1100})
            pg.on('pageerror', lambda e: print('PAGEERROR', e))
            await pg.goto('http://localhost:8799/_build/render/render.html')
            await pg.wait_for_function('window.ready === true', timeout=60000)
            items = [(x['slug'], x['render']) for x in PRODUCTS] + EXTRA
            for slug, (t, o, view) in items:
                if only and slug not in only: continue
                url = await pg.evaluate('([t,o,v]) => window.renderPart(t,o,v)', [t, o, view])
                im = Image.open(io.BytesIO(base64.b64decode(url.split(',')[1]))).convert('RGBA')
                bb = im.getchannel('A').point(lambda a: 255 if a > 10 else 0).getbbox()
                if bb: im = im.crop(bb)
                cw, ch = 800, 600; pad = 0.86
                sc = min(cw * pad / im.width, ch * pad / im.height)
                im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
                canvas = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); canvas.alpha_composite(im, ((cw - im.width) // 2, (ch - im.height) // 2))
                canvas.save(os.path.join(OUT, slug + '.webp'), quality=88, method=6)
                print('rendered', slug)
            await b.close()
    finally:
        srv.terminate()
asyncio.run(main(sys.argv[1:] or None))
