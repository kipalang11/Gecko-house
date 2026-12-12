import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':1180,'height':820},timezone_id='Asia/Seoul',has_touch=True); pg=await ctx.new_page(); errs=[];bad=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('response',lambda r: bad.append(r.url) if r.status>=400 else None)
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        print('tankN',await pg.evaluate("[__gh.S().B.tankN,__gh.S().B.cap,__gh.S().B.geckos.map(g=>g.tank)]"))
        # buy tank
        await pg.evaluate("(()=>{const S=__gh.S();S.B.coins=500;S.B.geckos.forEach(g=>g.fedG=__gh.gnow()-__gh.GDAY*3);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=store]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/k_store.png')
        await pg.click('[data-b=buyT]'); await pg.wait_for_timeout(300)
        print('after buy',await pg.evaluate("[__gh.S().B.tankN,__gh.S().B.cap,__gh.S().B.coins]"), await pg.inner_text('.tkbar'))
        await pg.screenshot(path='/home/claude/k_new.png')
        # go back to tank 0, open female, move to tank 2
        await pg.click('[data-b=tsel][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{})()")
        # feeding
        await pg.screenshot(path='/home/claude/k_btn.png'); await pg.click('.feedbtn',force=True); await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/k_feed.png')
        tr=await pg.locator('.twtray').bounding_box(); gk=await pg.locator('.bgk').first.bounding_box()
        await pg.mouse.move(tr['x']+tr['width']/2,tr['y']+tr['height']/2); await pg.mouse.down()
        for i in range(1,11):
            await pg.mouse.move(tr['x']+tr['width']/2+(gk['x']+gk['width']/2-tr['x']-tr['width']/2)*i/10, tr['y']+tr['height']/2+(gk['y']+gk['height']/2-tr['y']-tr['height']/2)*i/10); await pg.wait_for_timeout(30)
        await pg.screenshot(path='/home/claude/k_drag.png')
        await pg.mouse.up(); await pg.wait_for_timeout(400)
        print('msg1',await pg.inner_text('.bmsg')); print('chores',(await pg.inner_text('.chores'))[:200].replace(chr(10),' | ')); await pg.screenshot(path='/home/claude/k_after.png')
        # tap second gecko
        n=await pg.locator('.bgk.feed').count(); print('feed geckos',n)
        if n: await pg.locator('.bgk.feed').first.click(); await pg.wait_for_timeout(300)
        print('msg2',await pg.inner_text('.bmsg'), 'hunt', await pg.locator('.twtray').count())
        print('food',await pg.evaluate("__gh.S().B.geckos.map(g=>g.fedG)"))
        print('errs',errs,'bad',bad); await b.close()
asyncio.run(main())
