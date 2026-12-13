import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK="""(()=>{const D=Date;const base=+(localStorage.getItem('__base')||0);const off=base?base-D.now():0;
class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"""
async def setb(pg,v): await pg.evaluate("v=>localStorage.setItem('__base',String(v))",v); await pg.reload(); await pg.wait_for_timeout(300)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul'); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK)
        await pg.goto(U); noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()"); await setb(pg,noon)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4; await setb(pg,noon+add)
        print('fresh view:', await pg.evaluate("[...document.querySelectorAll('.view')].filter(v=>!v.classList.contains('hide')).map(v=>v.id).join()"))
        st={"at":"kid","player":"봄이","name":"귤이","step":"cert","aff":4,"morph":"tangerine","cards":[],"album":[],"journal":[]}
        await pg.evaluate("s=>localStorage.setItem('geckohouse.v2',s)",json.dumps(st)); await pg.reload(); await pg.wait_for_timeout(300)
        print('cert btn:', await pg.inner_text('#certBreed')); await pg.click('#certBreed'); await pg.wait_for_timeout(300)
        print('intro:', (await pg.inner_text('#breedBody'))[:40].replace('\n',' '))
        await pg.click('[data-b=pickM][data-v="1"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=bseekS]'); await pg.wait_for_timeout(300)
        for i in range(3):
            if await pg.locator('[data-b=bseek]').count()==0: break
            await pg.locator('[data-b=bseek]').nth(i).dispatch_event('click'); await pg.wait_for_timeout(250)
        print('seek msg:', (await pg.inner_text('.bmsg'))[:30])
        await pg.click('[data-b=bquizO]'); await pg.click('[data-b=bquizA][data-v="1"]'); await pg.wait_for_timeout(200)
        print('quiz msg:', (await pg.inner_text('.bmsg'))[:30], 'coins', await pg.evaluate("__gh.S().B.coins"))
        # open the second gecko (male) detail; snack, photo, sell twice
        await pg.locator('.rr .pic').nth(1).click(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=bsnack]'); await pg.wait_for_timeout(200); await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(200)
        await pg.click('[data-b=bphoto]'); await pg.wait_for_timeout(200); await pg.click('#mgov [data-m=close]'); await pg.wait_for_timeout(200)
        await pg.click('[data-b=petT]'); await pg.wait_for_timeout(200)
        print('sell visible when pet:', await pg.locator('[data-b=sell]').count())
        await pg.click('[data-b=petT]'); await pg.wait_for_timeout(200)
        await pg.click('[data-b=sell]'); await pg.wait_for_timeout(200); print('after 1st sell count', await pg.evaluate("__gh.S().B.geckos.length"), (await pg.inner_text('[data-b=sell]')))
        await pg.click('[data-b=sell]'); await pg.wait_for_timeout(200); print('after 2nd sell count', await pg.evaluate("__gh.S().B.geckos.length"))
        print('album', await pg.evaluate("JSON.stringify(__gh.S().album)"))
        await pg.click('#bookBtn'); await pg.click('[data-tab=album]'); await pg.wait_for_timeout(200); await pg.screenshot(path='/home/claude/alb.png')
        # lock
        late=await pg.evaluate("new Date(2026,11,12,23,30,0).getTime()"); await setb(pg,late)
        print('lock:', await pg.is_visible('#vLock'))
        # old pet-state migration
        await setb(pg,noon+add)
        old={"at":"home","player":"봄이","name":"노랑이","step":"pet","aff":4,"morph":"normal","cards":[],"album":[],"journal":[],"P":{"w":15},"pets":[{"id":1}]}
        await pg.evaluate("s=>localStorage.setItem('geckohouse.v2',s)",json.dumps(old)); await pg.reload(); await pg.wait_for_timeout(400)
        print('migrated view:', await pg.evaluate("[...document.querySelectorAll('.view')].filter(v=>!v.classList.contains('hide')).map(v=>v.id).join()"), await pg.evaluate("'P' in __gh.S()"))
        print('errs',errs); await b.close()
asyncio.run(main())
