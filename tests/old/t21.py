import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(U+'#fast'); await pg.reload(); await pg.evaluate("(()=>{let s=JSON.parse(localStorage.getItem('geckohouse.v2')||'{}');if(s.step!=='done'||s.at!=='breed'){s=Object.assign(s,{at:'breed',step:'done',cards:s.cards||[],album:s.album||[],journal:s.journal||[]});localStorage.setItem('geckohouse.v2',JSON.stringify(s))}})()"); await pg.reload(); await pg.wait_for_timeout(300); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="1"]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/r_room.png',full_page=True)
        await pg.click('.btabs [data-v=pair]'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pair]'); await pg.wait_for_timeout(1500)
        await pg.wait_for_timeout(1500)
        await pg.click('[data-b=temp][data-v="29"]'); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=room]'); await pg.wait_for_timeout(300)
        await pg.evaluate('window.scrollTo(0,300)'); await pg.screenshot(path='/home/claude/r_room2.png')
        await pg.locator('.bgk[data-b=open]').first.dispatch_event('click'); await pg.wait_for_timeout(400)
        print('detail', await pg.locator('#detBox').count())
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(300)
        for i in range(40):
            if await pg.locator('[data-b=hatch]').count(): break
            await pg.wait_for_timeout(1000)
        if await pg.locator('[data-b=hatch]').count(): await pg.click('[data-b=hatch]'); await pg.wait_for_timeout(300); await pg.click('[data-b=hclose]')
        print('bmsg', (await pg.inner_text('.bmsg'))[:60])
        await pg.click('.btabs [data-v=shop]'); await pg.wait_for_timeout(300); print('shop', await pg.locator('[data-b=adopt]').count())
        await pg.click('.btabs [data-v=dex]'); await pg.wait_for_timeout(300); print('dex', await pg.locator('.dx').count())
        print('errs',errs); await b.close()
asyncio.run(main())
