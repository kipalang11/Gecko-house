import asyncio,json,copy
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for vw,vh in [(1180,820),(390,844)]:
            pg=await b.new_page(viewport={'width':vw,'height':vh}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(U); await pg.evaluate("(()=>{let s=JSON.parse(localStorage.getItem('geckohouse.v2')||'{}');if(s.step!=='done'||s.at!=='breed'){s=Object.assign(s,{at:'breed',step:'done',cards:s.cards||[],album:s.album||[],journal:s.journal||[]});localStorage.setItem('geckohouse.v2',JSON.stringify(s))}})()"); await pg.reload(); await pg.wait_for_timeout(300); await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(200)
            await pg.click('.btabs [data-v=dex]'); await pg.wait_for_timeout(300)
            for i in range(30):
                await pg.mouse.move(vw*0.75,vh*0.6); await pg.mouse.wheel(0,400); await pg.wait_for_timeout(60)
            last=pg.locator('.dx').last; bb=await last.bounding_box()
            print(vw,'last dex bottom',round(bb['y']+bb['height']),'viewport',vh, errs)
            await pg.screenshot(path=f'/home/claude/d_{vw}.png'); await pg.close()
        await b.close()
asyncio.run(main())
