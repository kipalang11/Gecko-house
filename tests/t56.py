import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':390,'height':844}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        print('before:', await pg.inner_text('.tkbar b'))
        await pg.evaluate("document.querySelector('[data-b=tren]').click()"); await pg.wait_for_timeout(300)
        await pg.fill('#renIn','봄이의 숲'); await pg.locator('#mgov .mgbox').screenshot(path='/home/claude/quiz/ren.png')
        await pg.click('[data-m=renOk]'); await pg.wait_for_timeout(300)
        print('after:', await pg.inner_text('.tkbar b'), '| saved', await pg.evaluate("__gh.S().B.tanks[0].name"))
        await pg.evaluate("document.querySelector('[data-b=tren]').click()"); await pg.wait_for_timeout(200)
        await pg.click('[data-m=renDef]'); await pg.wait_for_timeout(300); print('default:', await pg.inner_text('.tkbar b'))
        await pg.evaluate("(()=>{const B=__gh.S().B;B.coins=500;__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=tab][data-v=inc]')?.click()"); await pg.wait_for_timeout(300)
        print('tabs', await pg.evaluate("[...document.querySelectorAll('[data-b=tab]')].map(b=>b.dataset.v+':'+b.textContent).join(',')"))
        btn=pg.locator('[data-b=buyInc]').first; print('inc btn', await btn.count(), await btn.inner_text() if await btn.count() else '')
        for i in range(4):
            if await pg.locator('[data-b=buyInc]').count()==0: break
            await pg.evaluate("document.querySelector('[data-b=buyInc]').click()"); await pg.wait_for_timeout(200)
        print('incUp', await pg.evaluate("__gh.S().B.incUp"), 'coins', await pg.evaluate("__gh.S().B.coins"), '| pill', await pg.evaluate("[...document.querySelectorAll('.pill')].map(x=>x.textContent).join(' ')"))
        await pg.locator('.box',has_text='인큐베이터').first.screenshot(path='/home/claude/quiz/inc.png')
        print('errs',errs); await b.close()
asyncio.run(main())
