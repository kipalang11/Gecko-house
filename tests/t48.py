import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1180,'height':820}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{const B=__gh.S().B;B.geckos.forEach(g=>g.fedG=__gh.gnow()-__gh.GDAY*4);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.feedbtn',force=True); await pg.wait_for_timeout(300)
        tr=await pg.locator('.twtray').bounding_box()
        await pg.mouse.move(tr['x']+20,tr['y']+20); await pg.mouse.down(); await pg.mouse.move(tr['x']-150,tr['y']+300,steps=5)
        print('ghost during drag', await pg.locator('.twghost').count())
        await pg.evaluate("document.querySelector('.twtray').dispatchEvent(new PointerEvent('pointercancel',{bubbles:true}))"); await pg.wait_for_timeout(150)
        print('ghost after cancel', await pg.locator('.twghost').count()); await pg.mouse.up()
        # sell reset
        gid=await pg.evaluate("__gh.S().B.geckos[1].id")
        await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]').click()"); await pg.wait_for_timeout(300)
        await pg.click('[data-b=sell]'); await pg.wait_for_timeout(200); print('1st', await pg.inner_text('[data-b=sell]'))
        await pg.wait_for_timeout(5300); print('after 5s', await pg.inner_text('[data-b=sell]'))
        await pg.click('[data-b=sell]'); await pg.wait_for_timeout(200); await pg.click('[data-b=bweigh]') if await pg.locator('[data-b=bweigh]').count() else await pg.click('[data-b=petT]')
        await pg.wait_for_timeout(300)
        if await pg.locator('#mgov [data-m=close]').count(): await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(300)
        if not await pg.locator('[data-b=sell]').count(): await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]').click()"); await pg.wait_for_timeout(300)
        print('after other action', await pg.inner_text('[data-b=sell]') if await pg.locator('[data-b=sell]').count() else 'no sell (pet?)')
        # hatch offline: egg ready in 10 min, advance 11 min
        await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs.push({id:B.seq++,g:{a:0,b:0,p:0,e:0,s:0,oc:5,hc:5},kn:[],pf:0,pm:0,sex:'f',temp:29,readyAt:Date.now()+600000});__gh.save()})()")
        base=await pg.evaluate("Date.now()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",base+11*60e3); await pg.reload(); await pg.wait_for_timeout(400)
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(200)
        print('hatch ready after offline', await pg.locator('[data-b=hatch]').count())
        print('errs',errs); await b.close()
asyncio.run(main())
