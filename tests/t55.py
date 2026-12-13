import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1180,'height':820}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        print('box:', (await pg.locator('.box',has_text='공부하고').inner_text()).replace('\n',' | ')[:200])
        await pg.evaluate("document.querySelector('[data-b=mgo][data-v=gk]').click()"); await pg.wait_for_timeout(300)
        print('first:', (await pg.inner_text('#mgov')).replace('\n',' ')[:80])
        await pg.click('[data-m=slv][data-v="2"]'); await pg.wait_for_timeout(200)
        for i in range(5):
            a=await pg.evaluate("(()=>{const m=__gh.mg();return m.cur.o.indexOf(m.cur.a)})()")
            await pg.click(f'[data-m=sans][data-v="{a}"]'); await pg.wait_for_timeout(150)
        t=(await pg.inner_text('#mgov')).replace('\n',' ')[:90]; print('win:',t)
        await pg.click('[data-m=pick][data-v=lamp]'); await pg.wait_for_timeout(200)
        print('lamp', await pg.evaluate("__gh.S().B.items.lamp"), 'mission game?', await pg.evaluate("JSON.stringify(__gh.S().B.ms.list)"))
        await pg.evaluate("document.querySelector('[data-b=mgo][data-v=ma]').click()"); await pg.wait_for_timeout(300)
        a=await pg.evaluate("(()=>{const m=__gh.mg();return (m.cur.o.indexOf(m.cur.a)+1)%m.cur.o.length})()")
        await pg.click(f'[data-m=sans][data-v="{a}"]'); await pg.wait_for_timeout(200)
        print('wrong:', (await pg.inner_text('#mgov')).replace('\n',' ')[:120])
        await pg.click('[data-m=snext]'); await pg.wait_for_timeout(200)
        for i in range(4):
            a=await pg.evaluate("(()=>{const m=__gh.mg();return (m.cur.o.indexOf(m.cur.a)+1)%m.cur.o.length})()")
            await pg.click(f'[data-m=sans][data-v="{a}"]'); await pg.wait_for_timeout(150)
            if await pg.locator('[data-m=snext]').count(): await pg.click('[data-m=snext]'); await pg.wait_for_timeout(150)
        print('lose:', (await pg.inner_text('#mgov')).replace('\n',' ')[:120])
        await pg.click('[data-m=close]'); await pg.wait_for_timeout(200)
        # crk mission win path
        await pg.evaluate("document.querySelector('[data-b=mgo][data-v=crk]').click()"); await pg.wait_for_timeout(200)
        await pg.evaluate("for(let i=0;i<10;i++){const c=document.createElement('div');c.className='mgc';document.getElementById('mgarea').appendChild(c);c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}"); await pg.wait_for_timeout(600)
        print('crk:', (await pg.inner_text('#mgov')).replace('\n',' ')[:100])
        await pg.click('[data-m=close]')
        await pg.set_viewport_size({'width':390,'height':844}); k=0
        for lv in ['7','1','2','3']:
            for sub in ['gk','ma']:
                for r in range(2):
                    await pg.evaluate(f"(()=>{{__gh.S().lv='{lv}';document.querySelector('[data-b=mgo][data-v={sub}]').click()}})()"); await pg.wait_for_timeout(250)
                    await pg.locator('#mgov .mgbox').screenshot(path=f'/home/claude/quiz/s{k:02d}.png'); k+=1
                    await pg.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await pg.wait_for_timeout(120)
        print('errs',errs); await b.close()
asyncio.run(main())
