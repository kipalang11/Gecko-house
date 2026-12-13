import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{const B=__gh.S().B;B.geckos[0].shedG=__gh.gnow()-1000;__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        gid=await pg.evaluate("__gh.S().B.geckos[0].id")
        async def openg(): 
            if await pg.locator('#detBox').count(): return
            await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]').click()"); await pg.wait_for_timeout(300)
        await openg()
        await pg.click('[data-b=bhand]'); await pg.wait_for_timeout(500)
        st=await pg.locator('#mgov .hstage2').bounding_box()
        t0=await pg.evaluate("__gh.S().B.geckos[0].tame")
        await pg.mouse.move(st['x']+60,st['y']+100); await pg.mouse.down()
        for i in range(60):
            await pg.mouse.move(st['x']+60+(i%2)*200, st['y']+100+(i%5)*20, steps=4)
        await pg.screenshot(path='/home/claude/pet.png'); await pg.mouse.up(); print('pm',await pg.evaluate('[window.__pm,window.__pd]'))
        await pg.evaluate("(()=>{const st=document.querySelector('#mgov .hstage2');window.__pm=0;st.addEventListener('pointermove',()=>window.__pm++);st.addEventListener('pointerdown',()=>window.__pd=(window.__pd||0)+1)})()");print('handlers',await pg.evaluate("!!document.querySelector('#mgov .hstage2').onpointermove"));print('gauge', await pg.inner_text('#pgt'), 'tame', t0,'->',await pg.evaluate("__gh.S().B.geckos[0].tame"))
        await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(300)
        for act in ['bweigh','bspray','bsnack','bphoto']:
            await openg()
            if await pg.locator(f'[data-b={act}]').count()==0: print('no',act); continue
            await pg.click(f'[data-b={act}]'); await pg.wait_for_timeout(1700)
            await pg.locator('#mgov .mgbox').screenshot(path=f'/home/claude/fx_{act}.png')
            await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(300)
        print('errs',errs); await b.close()
asyncio.run(main())
