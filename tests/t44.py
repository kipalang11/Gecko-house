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
        for r in range(6):
            await pg.click('[data-b=mgo][data-v=math]'); await pg.wait_for_timeout(150); await pg.click('[data-m=lv][data-v=e]'); await pg.wait_for_timeout(100)
            for i in range(3):
                a=await pg.evaluate("__gh.mg().cur.a"); await pg.click(f'[data-m=ans][data-v="{a}"]'); await pg.wait_for_timeout(80)
            if await pg.locator('[data-m=pick]').count(): await pg.click('[data-m=pick][data-v=lamp]')
            else: print('round',r+1,'no reward:', (await pg.inner_text('.mgbox'))[:60].replace('\n',' ')); await pg.click('#mgov [data-m=close]')
            await pg.wait_for_timeout(200)
        print('items',await pg.evaluate("JSON.stringify(__gh.S().B.items)"), await pg.locator('.note').filter(has_text='부스터').inner_text())
        print('errs',errs); await b.close()
asyncio.run(main())
