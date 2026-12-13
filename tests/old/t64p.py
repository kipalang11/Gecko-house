import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1194,'height':834}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs=[];B.tanks[0].floorG=__gh.gnow()-7*__gh.GDAY;B.tanks[0].poop=5;B.tanks[0].poopG=__gh.gnow()+9e9;__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(400)
        print('dirt', await pg.locator('.dirt').count(), await pg.evaluate("document.querySelector('[data-b=bfloor]')&&document.querySelector('[data-b=bfloor]').closest('.ch').textContent"))
        sc=pg.locator('.scene.bsc'); bb=await sc.bounding_box(); print('bb',bb); await pg.screenshot(path='/home/claude/quiz/f1p.png',full_page=True)
        await pg.evaluate("document.querySelector('[data-b=bfloor]').click()"); await pg.wait_for_timeout(600)
        bb=await sc.bounding_box(); await pg.screenshot(path='/home/claude/quiz/f2.png',clip=bb)
        await pg.wait_for_timeout(2200); print('after dirt', await pg.locator('.dirt').count(), await pg.locator('.sparkle').count())
        bb=await sc.bounding_box(); await pg.screenshot(path='/home/claude/quiz/f3.png',clip=bb)
        print('errs',errs); await b.close()
asyncio.run(main())
