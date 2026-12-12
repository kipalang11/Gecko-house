import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; bad=[]
        pg=await b.new_page(viewport={'width':390,'height':844}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('response',lambda r: bad.append(r.url) if r.status>=400 and 'localhost' in r.url else None)
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        ph=await pg.evaluate("__gh.gnow()%__gh.GDAY"); H3=20*60e3; add=0 if ph>=H3 else H3-ph+6e4
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon+add)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("""(()=>{const S=__gh.S(),B=S.B;B.eggs=[];B.tankN=2;B.cap=8;const ks=[{e:2},{st:1},{fan:'santa'}];B.geckos.forEach(g=>{g.fedG=-9e9});ks.forEach((g,i)=>B.geckos.push({id:B.seq++,name:'배고파'+i,g:Object.assign({a:0,b:0,p:0,e:0,s:0,oc:0,hc:0},g),kn:[],sex:'f',fedAt:0,fedG:-9e9,care:0,tame:0,cleanAt:Date.now(),bornAt:0,adultAt:0,gen:1,w:55,tank:0}));__gh.save()})()""")
        await pg.reload(); await pg.wait_for_timeout(500)
        print('hungry imgs', await pg.evaluate("[...document.querySelectorAll('.bsc img')].map(i=>i.getAttribute('src')).filter(s=>s.includes('hungry'))"))
        await pg.locator('.scene.bsc').screenshot(path='/home/claude/quiz/hungry_scene.png')
        print('bad',bad,'errs',errs); await b.close()
asyncio.run(main())
