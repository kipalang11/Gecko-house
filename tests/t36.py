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
        # white pair + pet tame 90 female
        await pg.evaluate("""(()=>{const S=__gh.S(),B=S.B;B.tankN=2;B.geckos[0].g={a:0,b:2,p:0,e:0,s:0,oc:5,hc:5};B.geckos[0].tame=90;B.geckos[0].pet=1;B.geckos[1].g={a:0,b:0,p:0,e:0,s:1,oc:5,hc:5};
        B.dex=['normal','hypo','tang','snow','superhypo','supertang','albino','blizzard','pattern','eclipse','supersnow','snowalb','tangelo','patalb'];B.starGift=1;
        B.eggs.push({id:B.seq++,g:{a:0,b:0,p:0,e:2,s:1,oc:10,hc:10},kn:[],pf:0,pm:0,sex:'f',temp:29,readyAt:Date.now()-1000});__gh.save()})()""")
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=pair]'); await pg.wait_for_timeout(300)
        print('pair notes:', [t for t in (await pg.inner_text('.pv')).split('\n') if '상상' in t])
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(300)
        await pg.click('[data-b=hatch]'); await pg.wait_for_timeout(900)
        if await pg.locator('[data-b=hclose]').count(): await pg.click('[data-b=hclose]'); await pg.wait_for_timeout(300)
        print('gift', await pg.evaluate("[__gh.S().B.rbGift,__gh.S().B.eggs.map(e=>e.g.fan)]"), (await pg.inner_text('.bmsg'))[:60])
        await pg.evaluate("(()=>{const S=__gh.S();S.B.eggs.forEach(e=>e.readyAt=Date.now()-1);__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(300); await pg.click('[data-b=hatch]'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/home/claude/rb_hatch.png')
        if await pg.locator('[data-b=hclose]').count(): await pg.click('[data-b=hclose]'); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=dex]'); await pg.wait_for_timeout(300)
        n=await pg.locator('.dx').count(); 
        for i in range(n-4,n): await pg.locator('.dx').nth(i).scroll_into_view_if_needed()
        await pg.locator('.dex').screenshot(path='/home/claude/rb_dex.png')
        print('errs',errs,'bad',bad); await b.close()
asyncio.run(main())
