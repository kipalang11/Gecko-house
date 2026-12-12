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
        # force missions to water,poop,photo
        await pg.evaluate("(()=>{const B=__gh.S().B;B.ms={day:Math.floor((Date.now()-new Date(2026,0,1).getTime())/864e5),list:[{k:'water',n:1,h:0},{k:'poop',n:1,h:0},{k:'photo',n:1,h:0}],bonus:0};B.tanks[0].poop=2;B.tanks[0].poopG=__gh.gnow()+9e9;__gh.save()})()")
        await pg.reload(); await pg.wait_for_timeout(300)
        print((await pg.inner_text('.msn'))[:120].replace('\n',' | '))
        c0=await pg.evaluate("__gh.S().B.coins")
        await pg.evaluate("document.querySelector('[data-b=bwater]').click()"); await pg.wait_for_timeout(200)
        await pg.evaluate("document.querySelector('[data-b=bpoop]').click()"); await pg.wait_for_timeout(200)
        gid=await pg.evaluate("__gh.S().B.geckos[0].id")
        await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{gid}\"]').click()"); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=bphoto]').click()"); await pg.wait_for_timeout(300); await pg.evaluate("(document.querySelector('#mgov [data-m=close]')||document.body).click()"); await pg.wait_for_timeout(1800)
        print('coins', c0,'->',await pg.evaluate("__gh.S().B.coins"),'stamps',await pg.evaluate("__gh.S().B.stamps"))
        await pg.locator('.msn').screenshot(path='/home/claude/msn.png')
        await pg.click('#sfxBtn'); print('sfx btn', await pg.inner_text('#sfxBtn'))
        print('errs',errs); await b.close()
asyncio.run(main())
