import asyncio,json,time
from playwright.async_api import async_playwright
U='file:///home/claude/gecko-house/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for hr,name in [(14,'day'),(21,'night')]:
            ctx=await b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul')
            pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.add_init_script("""(()=>{const H=%d;const D=Date;const base=new D();base.setHours(H,0,0,0);const off=base-D.now();
            const R=class extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"""%hr)
            await pg.goto(U); await pg.click('#doorBreed'); await pg.wait_for_timeout(200)
            await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(200)
            st=json.loads(await pg.evaluate("localStorage.getItem('geckohouse.v2')"))
            G=st['B']['geckos']; import copy
            for i,(nm,g,sx) in enumerate([('보리',{'a':2},'f'),('눈꽃',{'s':1},'m'),('주황',{'oc':80},'f'),('콩이',{'b':2},'f')]):
                x=copy.deepcopy(G[0]); x.update(id=50+i,name=nm,sex=sx); x['g']=dict(x['g'],**g); x.pop('first',None); G.append(x)
            st['B']['cap']=8
            await pg.evaluate("s=>localStorage.setItem('geckohouse.v2',s)",json.dumps(st)); await pg.reload(); await pg.click('#doorBreed'); await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'/home/claude/b_{name}.png',full_page=True)
            await pg.click('[data-b=tk][data-v="1"]'); await pg.wait_for_timeout(500); await pg.screenshot(path=f'/home/claude/b_{name}2.png',full_page=True)
            print(await pg.inner_text('.tkbar'))
            print(name,errs); await ctx.close()
        await b.close()
asyncio.run(main())
