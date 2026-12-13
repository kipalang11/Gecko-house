import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1180,'height':820}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon); await pg.reload(); await pg.wait_for_timeout(300)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("""(()=>{const B=__gh.S().B;B.tankN=2;B.cap=8;const f=B.geckos[0];for(let i=0;i<6;i++){B.geckos.push(Object.assign(JSON.parse(JSON.stringify(f)),{id:B.seq++,name:'F'+i,first:0,pet:0,tank:-1}))}
        B.geckos.forEach(g=>{g.fedG=__gh.gnow();g.tame=50});__gh.save()})()""")
        await pg.reload(); await pg.wait_for_timeout(300)
        print('pills', await pg.locator('.bh .pill').all_inner_texts())
        await pg.click('.btabs [data-v=pair]'); await pg.wait_for_timeout(300)
        why=await pg.locator('.pv ~ p, .pairwhy, .box p').all_inner_texts()
        print('pair btn disabled', await pg.locator('[data-b=pair]').is_disabled() if await pg.locator('[data-b=pair]').count() else 'none')
        print('why', [w for w in why if '자리' in w or '부화기' in w][:2])
        await pg.evaluate("(()=>{const B=__gh.S().B;B.eggs.push({id:B.seq++,g:{a:0,b:0,p:0,e:0,s:0,oc:5,hc:5},kn:[],pf:0,pm:0,sex:'f',temp:29,readyAt:Date.now()-1000});__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('.btabs [data-v=inc]'); await pg.wait_for_timeout(300)
        print('inc', (await pg.locator('.box').filter(has_text='인큐베이터').inner_text())[:120].replace('\n',' | '))
        await pg.click('.btabs [data-v=store]'); await pg.wait_for_timeout(300)
        print('tank price', await pg.locator('[data-b=buyT]').inner_text())
        print('errs',errs); await b.close()
asyncio.run(main())
