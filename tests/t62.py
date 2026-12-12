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
        seen=set()
        for i in range(12):
            await pg.evaluate("(()=>{const B=__gh.S().B;B.shop=null;B.coins=999;__gh.save()})()"); await pg.reload(); await pg.wait_for_timeout(200)
            await pg.evaluate("document.querySelector('[data-b=tab][data-v=shop]').click()"); await pg.wait_for_timeout(200)
            t=await pg.evaluate("JSON.stringify(__gh.S().B.shop.list.map(o=>[o.kn.join(''),o.price]))"); seen.add(t)
            if 'b' in t or 'e' in t or 'p' in t or 'a' in t:
                pass
        print(list(seen)[:6])
        await pg.evaluate("(()=>{const B=__gh.S().B;B.shop={day:'x',list:[]};__gh.save()})()")
        # force one double-het item into view
        await pg.evaluate("""(()=>{const B=__gh.S().B;const d=new Date();B.shop={day:d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate(),list:[{g:{a:2,b:1,p:0,e:0,s:0,oc:10,hc:10},kn:['b'],sex:'f',price:80,sold:0}]};__gh.save()})()""")
        await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('[data-b=tab][data-v=shop]').click()"); await pg.wait_for_timeout(300)
        txt=await pg.inner_text('#breedBody'); i=txt.find('알비노'); print(txt[i-40:i+120].replace('\n',' | '))
        print('errs',errs); await b.close()
asyncio.run(main())
