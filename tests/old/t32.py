import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':1180,'height':820},timezone_id='Asia/Seoul'); pg=await ctx.new_page(); errs=[];bad=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('response',lambda r: bad.append(r.url) if r.status>=400 else None)
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(200)
        await pg.evaluate("(()=>{const S=__gh.S();S.B.coins=999;__gh.save()})()")
        await pg.click('.btabs [data-v=store]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/i_store.png')
        for k in ['thermo','moss','plant','wood','stone']:
            await pg.click(f'[data-b=buyI][data-v={k}]'); await pg.wait_for_timeout(150)
        await pg.click('.btabs [data-v=room]'); await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/i_room.png')
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/i_inc.png')
        print('errs',errs,'bad',bad); await b.close()
asyncio.run(main())
