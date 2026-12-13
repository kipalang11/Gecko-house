import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1180,'height':820}); errs=[];bad=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('response',lambda r: bad.append(r.url) if r.status>=400 else None)
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="1"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("""(()=>{const B=__gh.S().B;B.geckos.forEach(g=>g.fedG=__gh.gnow()-__gh.GDAY*4);B.geckos[1].g={a:0,b:0,p:0,e:2,s:1,oc:5,hc:5};const T=B.tanks&&B.tanks[0];__gh.save()})()""")
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("(()=>{const B=__gh.S().B;B.tanks[0].poop=3;B.tanks[0].poopG=__gh.gnow()+9e9;__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(400)
        await pg.locator('.bsc').screenshot(path='/home/claude/dr_hungry.png')
        await pg.locator('.bsc [data-b=bpoop]').first.dispatch_event('click'); await pg.wait_for_timeout(450)
        await pg.locator('.bsc').screenshot(path='/home/claude/dr_poop1.png')
        await pg.wait_for_timeout(500); await pg.locator('.bsc').screenshot(path='/home/claude/dr_poop2.png')
        await pg.wait_for_timeout(800); print('poops left', await pg.locator('.bsc [data-b=bpoop]').count(), 'pfx', await pg.locator('.pfx').count())
        print('errs',errs,'bad',bad); await b.close()
asyncio.run(main())
