import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for vw,vh in [(1180,820),(390,844)]:
            pg=await b.new_page(viewport={'width':vw,'height':vh}); errs=[];bad=[]
            pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('response',lambda r: bad.append(r.url) if r.status>=400 else None)
            await pg.add_init_script(MOCK); await pg.goto(U)
            await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
            await pg.click('[data-b=pickM][data-v="1"]'); await pg.wait_for_timeout(300)
            await pg.evaluate("(()=>{const B=__gh.S().B;B.dex.push('raptor','hypo','star');__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
            await pg.click('.btabs [data-v=dex]'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/home/claude/dx_grid_{vw}.png')
            await pg.click('[data-b=dexI][data-v=raptor]'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/home/claude/dx_raptor_{vw}.png')
            await pg.click('[data-m=close]'); await pg.wait_for_timeout(300)
            await pg.click('[data-b=dexI][data-v=diablo]'); await pg.wait_for_timeout(300)
            print(vw,(await pg.inner_text('.mgbox'))[:80].replace('\n',' | '))
            await pg.mouse.click(5,5); await pg.wait_for_timeout(300); print('closed', await pg.locator('#mgov').count()==0)
            print('errs',errs,'bad',bad); await pg.close()
        await b.close()
asyncio.run(main())
