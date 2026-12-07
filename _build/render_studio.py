"""Studio catalogue shots: several sizes of each product on a seamless backdrop -> assets/img/p/<slug>.webp (opaque)."""
import asyncio, base64, io, os, sys, subprocess, time
sys.path.insert(0, os.path.dirname(__file__))
from catalog import PRODUCTS
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'img', 'p')
from PIL import ImageChops
def autoframe(im, out=(1000, 750), margin=0.16):
    bg = Image.new('RGB', im.size, im.getpixel((5, 5)))
    diff = ImageChops.difference(im, bg).convert('L').point(lambda v: 255 if v > 14 else 0)
    bb = diff.getbbox() or (0, 0, im.width, im.height)
    x0, y0, x1, y1 = bb; w, h = x1 - x0, y1 - y0
    w2, h2 = w * (1 + 2 * margin), h * (1 + 2 * margin)
    ar = out[0] / out[1]
    if w2 / h2 < ar: w2 = h2 * ar
    else: h2 = w2 / ar
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    box = [cx - w2 / 2, cy - h2 / 2, cx + w2 / 2, cy + h2 / 2]
    canvas = Image.new('RGB', (int(w2) + 2, int(h2) + 2), im.getpixel((5, 5)))
    canvas.paste(im, (int(-box[0]), int(-box[1])))
    return canvas.resize(out, Image.LANCZOS)
async def main(only=None):
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8799'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
            pg = await b.new_page(viewport={'width': 1600, 'height': 1200})
            pg.on('pageerror', lambda e: print('PAGEERROR', e))
            await pg.goto('http://localhost:8799/_build/render/studio.html'); await pg.wait_for_function('window.ready===true', timeout=60000)
            for pr in PRODUCTS:
                if only and pr['slug'] not in only: continue
                t, o, view = pr['render']
                url = await pg.evaluate('([t,o,v]) => window.shoot(t,o,v)', [t, o, view])
                im = Image.open(io.BytesIO(base64.b64decode(url.split(',')[1]))).convert('RGB')
                im = autoframe(im)
                im.save(os.path.join(OUT, pr['slug'] + '.webp'), quality=84, method=6); print('shot', pr['slug'])
            await b.close()
    finally: srv.terminate()
asyncio.run(main(sys.argv[1:] or None))
