import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':390,'height':844}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(400)
        print('msg:', await pg.inner_text('.bmsg'))
        print('eggs', await pg.evaluate("JSON.stringify(__gh.S().B.eggs.map(e=>e.g.fan))"), 'flag', await pg.evaluate("__gh.S().B.xm2026"))
        await pg.locator('.scene.bsc').screenshot(path='/home/claude/quiz/xm_scene.png')
        await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs.forEach(e=>e.readyAt=0);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=tab][data-v=inc]').click()"); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=hatch]').click()"); await pg.wait_for_timeout(4000)
        await pg.screenshot(path='/home/claude/quiz/xm_hatch.png')
        print('dex', await pg.evaluate("JSON.stringify(__gh.S().B.dex)"))
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=tab][data-v=dex]').click()"); await pg.wait_for_timeout(300)
        print('dex head', (await pg.inner_text('#breedBody'))[:80].replace('\n',' '))
        print('reload eggs again', await pg.evaluate("__gh.S().B.eggs.length"))
        print('errs',errs); await b.close()
asyncio.run(main())
