import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':1180,'height':820},color_scheme='dark'); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        gid=await pg.evaluate("__gh.S().B.geckos[1].id")
        await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]').click()"); await pg.wait_for_timeout(300)
        await pg.click('[data-b=bweigh]'); await pg.wait_for_timeout(1600); await pg.screenshot(path='/home/claude/dk_weigh.png')
        await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(200)
        await pg.click('[data-b=mgo][data-v=math]'); await pg.wait_for_timeout(200); await pg.screenshot(path='/home/claude/dk_math.png')
        print('errs',errs); await b.close()
asyncio.run(main())
