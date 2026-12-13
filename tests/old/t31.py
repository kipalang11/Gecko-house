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
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=(H3-ph-3600e3) if ph<H3 else (2*H3-ph+3600e3)
        add2=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add2)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(200)
        await pg.evaluate("""(()=>{const S=__gh.S();const base=S.B.geckos[0];const L=[{a:2,b:2,e:2},{s:2,e:2},{a:2,e:2},{oc:90},{b:2},{e:2},{a:2,s:1},{hc:90}];
        L.forEach((x,i)=>{const g=JSON.parse(JSON.stringify(base));g.id='t'+i;g.name='T'+i;g.g=Object.assign({a:0,b:0,p:0,e:0,s:0,oc:10,hc:10},x);g.tank=0;g.bornAt=Date.now();g.adultAt=Date.now()+864e5*30;S.B.geckos.push(g)});__gh.save()})()""")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add2+60e3); await pg.reload(); await pg.wait_for_timeout(600)
        print('awake',await pg.evaluate("__gh.awake()"))
        await pg.screenshot(path='/home/claude/baby_night.png'); print(await pg.locator('.scene').count())
        print('errs',errs,'bad',bad); await b.close()
asyncio.run(main())
