import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for vw,vh in [(1180,820),(390,844)]:
            pg=await b.new_page(viewport={'width':vw,'height':vh}); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.add_init_script(MOCK); await pg.goto(U)
            noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
            await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
            ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
            await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
            await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
            await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
            await pg.evaluate("(()=>{const B=__gh.S().B;B.geckos[0].fedG=__gh.gnow()-__gh.GDAY*3;B.geckos[1].fedG=__gh.gnow()-__gh.GDAY*.6;__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(400)
            await pg.locator('.bsc').screenshot(path=f'/home/claude/f_hungry_{vw}.png')
            await pg.click('.feedbtn',force=True); await pg.wait_for_timeout(300)
            await pg.locator('.bsc').screenshot(path=f'/home/claude/f_mode_{vw}.png')
            await pg.locator('.bgk.feed').first.dispatch_event('click'); await pg.wait_for_timeout(500)
            await pg.locator('.bsc').screenshot(path=f'/home/claude/f_yum_{vw}.png')
            await pg.click('[data-b=mgo][data-v=mem]'); await pg.wait_for_timeout(300)
            await pg.click('[data-m=card][data-v="0"]'); await pg.click('[data-m=card][data-v="1"]'); await pg.wait_for_timeout(100)
            await pg.screenshot(path=f'/home/claude/f_mem_{vw}.png')
            await pg.click('[data-m=close]'); await pg.wait_for_timeout(200)
            await pg.click('[data-b=mgo][data-v=crk]'); await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'/home/claude/f_crk_{vw}.png')
            print(vw,'errs',errs); await pg.close()
        await b.close()
asyncio.run(main())
async def hand():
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
        await pg.evaluate("(()=>{const B=__gh.S().B;B.geckos[1].g={a:0,b:0,p:0,e:0,s:0,oc:5,hc:90};__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        for i,gid in enumerate(await pg.evaluate("__gh.S().B.geckos.map(g=>g.id)")):
            await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]').click()"); await pg.wait_for_timeout(300)
            await pg.click('[data-b=bhand]'); await pg.wait_for_timeout(900)
            await pg.screenshot(path=f'/home/claude/h_{i}.png'); await pg.click('[data-m=close]'); await pg.wait_for_timeout(300)
        print('hand errs',errs); await b.close()
asyncio.run(hand())
