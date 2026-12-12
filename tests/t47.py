import asyncio,json,re
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html'
DB={}
async def handler(route):
    req=route.request; m=re.search(r'/saves/([0-9a-f]+)',req.url); id=m.group(1)
    if req.method=='GET':
        if id in DB: await route.fulfill(status=200,content_type='application/json',body=json.dumps({'fields':DB[id]}))
        else: await route.fulfill(status=404,body='{}')
    else:
        DB[id]=json.loads(req.post_data)['fields']; await route.fulfill(status=200,content_type='application/json',body='{}')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':1180,'height':820}); await ctx.route('**/firestore.googleapis.com/**',handler)
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(U); await pg.wait_for_timeout(400)
        async def login(n,pin,new=False):
            await pg.fill('#lgName',n); await pg.fill('#lgPin',pin); await pg.click('#lgGo'); await pg.wait_for_timeout(400)
            if new: await pg.click('#lgYes'); await pg.wait_for_timeout(500)
        await login('봄이','1111',True)
        await pg.evaluate("(()=>{const S=__gh.S();S.name='노랑이';S.tagA='bom';__gh.save()})()"); await pg.wait_for_timeout(300)
        print('out btn', await pg.inner_text('#outBtn'))
        await pg.click('#outBtn'); await pg.wait_for_timeout(1500)
        print('login shown', await pg.is_visible('#loginOv'), 'ids', await pg.inner_text('#lgIds'))
        await login('사랑이','2222',True)
        print('sarang fresh tag', await pg.evaluate("__gh.S().tagA||null"))
        await pg.evaluate("(()=>{const S=__gh.S();S.tagA='sarang';__gh.save()})()"); await pg.wait_for_timeout(300)
        await pg.click('#outBtn'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/home/claude/w_ids.png')
        await pg.click('.lgid[data-n="봄이"]'); await pg.fill('#lgPin','1111'); await pg.click('#lgGo'); await pg.wait_for_timeout(600)
        print('bom tag', await pg.evaluate("__gh.S().tagA"), await pg.evaluate("__gh.S().name"))
        # auto-out: fake inactivity
        await pg.goto('http://localhost:8766/img/scale.webp'); await pg.wait_for_timeout(200)
        await pg.evaluate("(()=>{localStorage.setItem('geckohouse.act',JSON.stringify(Date.now()-31*60e3))})()")
        await pg.goto(U); await pg.wait_for_timeout(800)
        print('after idle reload login shown', await pg.is_visible('#loginOv'), (await pg.inner_text('#lgMsg'))[:25])
        await pg.click('.lgid[data-n="봄이"]'); await pg.fill('#lgPin','1111'); await pg.click('#lgGo'); await pg.wait_for_timeout(600)
        print('bom after idle', await pg.evaluate("__gh.S().tagA"))
        print('errs',errs,'DB',len(DB)); await b.close()
asyncio.run(main())
