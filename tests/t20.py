import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(U); await pg.fill('#inPlayer','봄이'); await pg.fill('#inName','노랑이'); await pg.click('#startBtn')
        for q in range(4):
            for i in range(3):
                bs=pg.locator('[data-o]')
                if await bs.count()==0: break
                await bs.nth(1 if q!=1 else 0).click(); await pg.wait_for_timeout(1700)
                if 'yes' in (await pg.inner_html('#qbox')) or await pg.locator('#goGame').count(): break
        await pg.wait_for_timeout(500)
        if await pg.locator('#goGame').count(): await pg.click('#goGame')
        await pg.wait_for_timeout(500)
        print('bubble:',await pg.inner_text('#bubble'),'| pill:',await pg.inner_text('#pill'),'| panel:',(await pg.inner_text('#panel'))[:30].replace('\n',' '))
        print('errs',errs); await b.close()
asyncio.run(main())
