import asyncio,sys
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
    await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs=[];B.tankN=3;B.cap=12;__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('[data-b=bview]').click()"); await pg.wait_for_timeout(600)
    print(tag,'vwrap',await pg.locator('.vwrap').count(),'ctl',await pg.locator('#vctl.show').count(), await pg.inner_text('#vctl'))
    await pg.screenshot(path=f'/home/claude/quiz/view_{tag}.png')
    await pg.wait_for_timeout(3800); print(tag,'hidden ctl', await pg.locator('#vctl.show').count())
    await pg.mouse.click(w/2,h/2); await pg.wait_for_timeout(300); print(tag,'tap shows', await pg.locator('#vctl.show').count())
    await pg.click('[data-vv=n]'); await pg.wait_for_timeout(300); print(tag,'tank', await pg.evaluate("document.querySelector('.vtop span').textContent"))
    await pg.click('[data-vv=x]'); await pg.wait_for_timeout(400); print(tag,'exit', await pg.locator('.vwrap').count(), await pg.locator('#vctl').count(), await pg.locator('.blay').count())
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        await run(b,390,844,'phone',errs); await run(b,1194,834,'ipad',errs)
        print('errs',errs); await b.close()
asyncio.run(main())
