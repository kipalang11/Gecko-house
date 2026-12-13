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
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        # math
        await pg.click('[data-b=mgo][data-v=math]'); await pg.wait_for_timeout(200)
        await pg.click('[data-m=lv][data-v=mix]'); await pg.wait_for_timeout(200)
        for i in range(3):
            q=await pg.inner_text('.mgq'); print('Q',q)
            a=await pg.evaluate("__gh.mg().cur.a"); opts=await pg.evaluate("__gh.mg().cur.o"); print('  ans',a,opts)
            await pg.click(f'[data-m=ans][data-v="{a}"]'); await pg.wait_for_timeout(150)
        await pg.screenshot(path='/home/claude/mg_win.png')
        await pg.click('[data-m=pick][data-v=lamp]'); await pg.wait_for_timeout(300)
        # memory
        await pg.click('[data-b=mgo][data-v=mem]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='/home/claude/mg_mem0.png')
        cards=await pg.evaluate("__gh.mg().cards.map(c=>c.k)")
        done=set()
        for i,k in enumerate(cards):
            if i in done: continue
            j=[x for x in range(len(cards)) if cards[x]==k and x!=i][0]
            await pg.click(f'[data-m=card][data-v="{i}"]'); await pg.click(f'[data-m=card][data-v="{j}"]'); await pg.wait_for_timeout(100); done|={i,j}
        await pg.wait_for_timeout(600)
        print('mem win', await pg.locator('[data-m=pick]').count())
        await pg.click('[data-m=pick][data-v=vit]'); await pg.wait_for_timeout(300)
        # crickets
        await pg.click('[data-b=mgo][data-v=crk]'); await pg.wait_for_timeout(700)
        for k in range(40):
            c=pg.locator('.mgc:not(.got)')
            if await c.count():
                try: await c.first.dispatch_event('pointerdown')
                except: pass
            if await pg.locator('[data-m=pick]').count(): break
            await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/mg_crk.png')
        print('crk win', await pg.locator('[data-m=pick]').count())
        if await pg.locator('[data-m=pick]').count(): await pg.click('[data-m=pick][data-v=lamp]')
        await pg.wait_for_timeout(300)
        print('items',await pg.evaluate("[JSON.stringify(__gh.S().B.items),JSON.stringify(__gh.S().B.bst)]"))
        await pg.locator('.box').filter(has_text='부스터 얻기').screenshot(path='/home/claude/mg_box.png')
        print('errs',errs,'bad',bad); await b.close()
asyncio.run(main())
