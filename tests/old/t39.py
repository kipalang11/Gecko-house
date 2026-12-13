import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK); await pg.goto(U)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=shop]'); await pg.wait_for_timeout(200)
        for i in range(4):
            l=await pg.evaluate("JSON.stringify(__gh.S().B.shop.list.map(o=>o.g))"); t=await pg.inner_text('[data-b=shopRef]'); d=await pg.locator('[data-b=shopRef]').is_disabled()
            print(i,t,d,l[:60])
            if not d: await pg.click('[data-b=shopRef]'); await pg.wait_for_timeout(200)
        print('errs',errs); await b.close()
asyncio.run(main())
