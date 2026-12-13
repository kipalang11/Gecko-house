import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def run(b,w,h,tag,errs):
    pg=await b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script(MOCK); await pg.goto(U)
    noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
    await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
    await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
    await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
    await pg.screenshot(path=f'/home/claude/quiz/k_top_{tag}.png',clip={'x':0,'y':0,'width':w,'height':260})
    await pg.evaluate("document.querySelector('[data-b=tab][data-v=inc]').click()"); await pg.wait_for_timeout(300)
    bb=await pg.locator('.box',has_text='인큐베이터').first.bounding_box(); await pg.screenshot(path=f'/home/claude/quiz/k_inc_{tag}.png',clip=bb)
    await pg.evaluate("document.querySelector('[data-b=tab][data-v=store]').click()"); await pg.wait_for_timeout(300)
    bb=await pg.locator('.kidbox').first.bounding_box(); await pg.screenshot(path=f'/home/claude/quiz/k_store_{tag}.png',clip=bb)
    await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs.forEach(e=>e.readyAt=0);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('[data-b=tab][data-v=inc]').click()"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('[data-b=hatch]').click()"); await pg.wait_for_timeout(3000)
    bb=await pg.locator('.hbox').bounding_box(); await pg.screenshot(path=f'/home/claude/quiz/k_hatch_{tag}.png',clip=bb)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        await run(b,390,844,'phone',errs); await run(b,1194,834,'ipad',errs)
        print('errs',errs); await b.close()
asyncio.run(main())
