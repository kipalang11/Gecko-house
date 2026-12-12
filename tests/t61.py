import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
MOCK=open('/home/claude/t29.py').read().split('MOCK="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1180,'height':820}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.goto(U)
        noon=await pg.evaluate("new Date(2026,11,12,12,0,0).getTime()")
        await pg.evaluate("v=>localStorage.setItem('__base',String(v))",noon)
        await pg.evaluate("localStorage.setItem('geckohouse.v2',JSON.stringify({at:'breed',step:'done',cards:[],album:[],journal:[]}))"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("""(()=>{const B=__gh.S().B;B.eggs=[];const f=B.geckos.find(g=>g.sex==='f'),m=B.geckos.find(g=>g.sex==='m');f.g.fan='santa';B.selF=f.id;B.selM=m.id;__gh.save()})()""")
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=tab][data-v=pair]').click()"); await pg.wait_for_timeout(300)
        print([t for t in (await pg.inner_text('#breedBody')).split('\n') if '상상 모프' in t])
        print('errs',errs); await b.close()
asyncio.run(main())
