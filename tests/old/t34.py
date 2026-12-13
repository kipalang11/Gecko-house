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
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        # make dex 9, then trigger 10th via hatch path: set dex 10 + pend through addDex call indirectly: simulate
        await pg.evaluate("(()=>{const S=__gh.S();S.B.dex=['normal','hypo','tang','snow','superhypo','supertang','albino','blizzard','pattern'];__gh.save()})()")
        # set eggs: one egg with eclipse genes ready -> hatch to add 10th
        await pg.evaluate("(()=>{const S=__gh.S();S.B.eggs.push({id:S.B.seq++,g:{a:0,b:0,p:0,e:2,s:0,oc:10,hc:10},kn:[],pf:0,pm:0,sex:'f',temp:29,readyAt:Date.now()-1000});__gh.save()})()")
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=hatch]'); await pg.wait_for_timeout(800)
        cl=pg.locator('[data-b=hclose]')
        if await cl.count(): await cl.click(); await pg.wait_for_timeout(300)
        print('pend/gift',await pg.evaluate("[__gh.S().B.starGift,__gh.S().B.starPend,__gh.S().B.eggs.map(e=>e.gift||0)]"))
        print('msg',(await pg.inner_text('.bmsg'))[:80])
        # hatch the gift egg
        await pg.evaluate("(()=>{const S=__gh.S();S.B.eggs.forEach(e=>e.readyAt=Date.now()-1);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=hatch]'); await pg.wait_for_timeout(900)
        await pg.screenshot(path='/home/claude/star_hatch.png')
        cl=pg.locator('[data-b=hclose]')
        if await cl.count(): await cl.click(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=dex]'); await pg.wait_for_timeout(300)
        await pg.locator('.dx').last.screenshot(path='/home/claude/star_dex.png')
        print('errs',errs,'bad',bad); await b.close()
asyncio.run(main())
