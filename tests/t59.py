import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; bad=[]
        pg=await b.new_page(viewport={'width':390,'height':844}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('response',lambda r: bad.append(r.url) if r.status>=400 and 'localhost' in r.url else None)
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs=[];B.geckos.forEach(g=>g.fedG=-9e9);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('[data-b=bhunt]').click()"); await pg.wait_for_timeout(300)
        gid=await pg.evaluate("__gh.S().B.geckos[0].id")
        await pg.evaluate(f"document.querySelector('.bgk[data-v=\"{gid}\"]').click()"); await pg.wait_for_timeout(250)
        print('yum img', await pg.evaluate(f"document.querySelector('.bgk[data-v=\"{gid}\"] img').getAttribute('src')"))
        await pg.locator('.scene.bsc').screenshot(path='/home/claude/quiz/yum.png')
        await pg.wait_for_timeout(2000)
        print('after', await pg.evaluate(f"document.querySelector('.bgk[data-v=\"{gid}\"] img').getAttribute('src')"))
        await pg.evaluate("document.querySelector('[data-b=bhstop]')&&document.querySelector('[data-b=bhstop]').click()"); await pg.wait_for_timeout(200)
        await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]')?.click()"); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=bhand]').click()"); await pg.wait_for_timeout(400)
        print('hand before', await pg.evaluate("[...document.querySelectorAll('.hstage2 img')].map(i=>i.getAttribute('src'))"))
        bx=await pg.locator('.hstage2').bounding_box(); cx,cy=bx['x']+bx['width']/2,bx['y']+bx['height']/2
        await pg.mouse.move(cx-80,cy); await pg.mouse.down()
        for i in range(30): await pg.mouse.move(cx-80+(i%2)*160,cy+(i%3)*5,steps=4)
        await pg.mouse.up(); await pg.wait_for_timeout(300)
        print('hand after', await pg.evaluate("[...document.querySelectorAll('.hstage2 img')].map(i=>i.getAttribute('src'))"))
        await pg.locator('#mgov .mgbox').screenshot(path='/home/claude/quiz/petting.png')
        print('bad',bad,'errs',errs); await b.close()
asyncio.run(main())
