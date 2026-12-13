import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK="""(()=>{const D=Date;const base=+(localStorage.getItem('__base')||0);const hr=new D().getHours();const off=base?base-D.now():(hr>=23||hr<7)?-10*3600e3:0;
class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"""
async def setb(pg,v): await pg.evaluate("v=>localStorage.setItem('__base',String(v))",v); await pg.reload(); await pg.wait_for_timeout(300)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':1180,'height':820},timezone_id='Asia/Seoul'); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK)
        await pg.goto(U); noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()"); await setb(pg,noon)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4; await setb(pg,noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(200)
        await pg.evaluate("(()=>{const S=__gh.S();S.B.coins=500;S.B.geckos.forEach(g=>g.fedG=__gh.gnow()-__gh.GDAY*3);__gh.save()})()")
        await pg.click('.btabs [data-v=store]'); await pg.wait_for_timeout(300)
        for k in ['dubia','cal','thermo','plant','wood']:
            await pg.click(f'[data-b=buyI][data-v={k}]'); await pg.wait_for_timeout(150)
        await pg.screenshot(path='/home/claude/store.png')
        print('coins', await pg.evaluate("__gh.S().B.coins"), 'items', await pg.evaluate("JSON.stringify(__gh.S().B.items)"), 'eq', await pg.evaluate("JSON.stringify(__gh.S().B.tanks[0].eq)"))
        await pg.click('.btabs [data-v=room]'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=bfood][data-v=dubia]'); await pg.click('[data-b=bcal]'); await pg.click('.chores [data-b=bhunt]'); await pg.wait_for_timeout(400)
        n=await pg.locator('.hunt').count()
        for i in range(n): await pg.locator('.hunt').nth(0).dispatch_event('click'); await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(900)
        print('dubia left', await pg.evaluate("__gh.S().B.items.dubia"), 'temp chore', 'temp' in (await pg.inner_text('.chores')))
        await pg.locator('.rr .pic').nth(0).click(); await pg.wait_for_timeout(300)
        print('price:', (await pg.inner_text('.pbox'))[:160].replace('\n',' | '))
        print('errs',errs); await b.close()
asyncio.run(main())
