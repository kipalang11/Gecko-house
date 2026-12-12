import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1180,'height':820},color_scheme='dark'); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        gid=await pg.evaluate("__gh.S().B.geckos[0].id")
        await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]')?.click()"); await pg.wait_for_timeout(400)
        el=pg.locator('h4',has_text='개체 점수'); await el.scroll_into_view_if_needed()
        bx=await el.bounding_box(); await pg.screenshot(path='/home/claude/quiz/score.png',clip={'x':bx['x']-10,'y':bx['y']-10,'width':560,'height':200})
        print('errs',errs); await b.close()
asyncio.run(main())
