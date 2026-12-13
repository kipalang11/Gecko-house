import asyncio,json,copy
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK="""(()=>{const D=Date;const base=+(localStorage.getItem('__base')||0);const off=base?base-D.now():0;
class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for wd,ht,tag in [(1180,820,'L'),(390,844,'P')]:
          for want in ['day','night']:
            ctx=await b.new_context(viewport={'width':wd,'height':ht},timezone_id='Asia/Seoul'); pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK)
            await pg.goto(U); noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
            await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload()
            ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3
            add=(0 if ph>=H3 else H3-ph+6e4) if want=='night' else (0 if ph<H3 else 3600e3-ph+6e4)
            await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add); await pg.reload()
            await pg.evaluate("(()=>{let s=JSON.parse(localStorage.getItem('geckohouse.v2')||'{}');if(s.step!=='done'||s.at!=='breed'){s=Object.assign(s,{at:'breed',step:'done',cards:s.cards||[],album:s.album||[],journal:s.journal||[]});localStorage.setItem('geckohouse.v2',JSON.stringify(s))}})()"); await pg.reload(); await pg.wait_for_timeout(300); await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(200)
            st=json.loads(await pg.evaluate("localStorage.getItem('geckohouse.v2')")); G=st['B']['geckos']
            for i,(nm,g,sx,ad) in enumerate([('콩이',{},'m',1),('별이',{'s':1},'m',1),('보리',{'a':2},'f',1),('아기',{'oc':60},'f',0),('주황',{'oc':80},'f',1)]):
                x=copy.deepcopy(G[0]); x.update(id=50+i,name=nm,sex=sx); x['g']=dict(x['g'],**g); x.pop('first',None); x.pop('tank',None)
                if not ad: x['adultAt']=9e15
                G.append(x)
            st['B']['cap']=10
            await pg.evaluate("s=>localStorage.setItem('geckohouse.v2',s)",json.dumps(st)); await pg.reload(); await pg.evaluate("(()=>{let s=JSON.parse(localStorage.getItem('geckohouse.v2')||'{}');if(s.step!=='done'||s.at!=='breed'){s=Object.assign(s,{at:'breed',step:'done',cards:s.cards||[],album:s.album||[],journal:s.journal||[]});localStorage.setItem('geckohouse.v2',JSON.stringify(s))}})()"); await pg.reload(); await pg.wait_for_timeout(300); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'/home/claude/t25_{tag}_{want}.png',full_page=(tag=='P'))
            await pg.click('[data-b=tsel][data-v="1"]'); await pg.wait_for_timeout(500)
            print(tag,want,await pg.inner_text('.tkbar b'), errs)
            if tag=='L' and want=='day': await pg.screenshot(path=f'/home/claude/t25_{tag}_{want}2.png')
            await ctx.close()
        await b.close()
asyncio.run(main())
