import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul',has_touch=True); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("""(()=>{const B=__gh.S().B;B.items={lamp:1,vit:1};B.eggs.push({id:B.seq++,g:{a:0,b:0,p:0,e:0,s:0,oc:5,hc:5},kn:[],pf:0,pm:0,sex:'f',temp:29,readyAt:Date.now()+600000});
        B.geckos.push(Object.assign({},B.geckos[0],{id:B.seq++,name:'아가',first:0,pet:0,bornAt:Date.now()-60000,adultAt:Date.now()+1200000,tank:0}));__gh.save()})()""")
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(200)
        r0=await pg.evaluate("__gh.S().B.eggs[0].readyAt-Date.now()"); await pg.click('[data-b=useLamp]'); await pg.wait_for_timeout(200)
        r1=await pg.evaluate("__gh.S().B.eggs[0].readyAt-Date.now()"); print('lamp',round(r0/1000),'->',round(r1/1000))
        await pg.click('.btabs [data-v=room]'); await pg.wait_for_timeout(200)
        g=await pg.evaluate("__gh.S().B.geckos.find(x=>x.name==='아가').id")
        await pg.evaluate(f"document.querySelector('.rr [data-b=open][data-v=\"{g}\"]').click()"); await pg.wait_for_timeout(300)
        a0=await pg.evaluate("__gh.S().B.geckos.find(x=>x.name==='아가').adultAt-Date.now()"); await pg.click('[data-b=useVit]'); await pg.wait_for_timeout(200)
        a1=await pg.evaluate("__gh.S().B.geckos.find(x=>x.name==='아가').adultAt-Date.now()"); print('vit',round(a0/1000),'->',round(a1/1000))
        await pg.click('[data-b=mgo][data-v=math]'); await pg.wait_for_timeout(200); await pg.click('[data-m=lv][data-v=g]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='/home/claude/mg_phone.png')
        print('errs',errs); await b.close()
asyncio.run(main())
