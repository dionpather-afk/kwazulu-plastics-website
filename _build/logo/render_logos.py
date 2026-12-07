import asyncio, subprocess, sys, time
from playwright.async_api import async_playwright
ROOT='/home/claude/kzp'
async def main():
    srv=subprocess.Popen([sys.executable,'-m','http.server','8798'],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(); pg=await b.new_page(device_scale_factor=3)
            pg.on('pageerror',lambda e:print('ERR',e))
            await pg.goto('http://localhost:8798/_build/logo/concepts.html'); await pg.wait_for_function('window.ready')
            jobs=[]
            jobs=[('C-h',  'C',1,0,1),('C-h-dark','C',1,1,1),('C-nav','C',1,0,0),('C-nav-dark','C',1,1,0),('C-mark','C',0,0,0)]
            for j in jobs: await pg.evaluate('a=>make(...a)', list(j))
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            for j in jobs:
                el=await pg.query_selector('#'+j[0]); await el.screenshot(path=f'/tmp/logo-{j[0]}.png', omit_background=True)
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
