import asyncio,json,re
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html'
DB={}
async def handler(route):
    req=route.request; m=re.search(r'/saves/([0-9a-f]+)',req.url); id=m.group(1)
    if req.method=='GET':
        if id in DB: await route.fulfill(status=200,content_type='application/json',body=json.dumps({'fields':DB[id]}))
        else: await route.fulfill(status=404,body='{}')
    elif req.method=='PATCH':
        DB[id]=json.loads(req.post_data)['fields']; await route.fulfill(status=200,content_type='application/json',body='{}')
    else: await route.fulfill(status=200,body='{}')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def dev(tag):
            ctx=await b.new_context(viewport={'width':390,'height':844}); await ctx.route('**/firestore.googleapis.com/**',handler); pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto(U); await pg.wait_for_timeout(500); return ctx,pg,errs
        c1,p1,e1=await dev('A')
        print('login visible', await p1.is_visible('#loginOv'))
        await p1.screenshot(path='/home/claude/w_login.png')
        await p1.fill('#lgName','봄이'); await p1.fill('#lgPin','1234'); await p1.click('#lgGo'); await p1.wait_for_timeout(400)
        print('msg', await p1.inner_text('#lgMsg'))
        await p1.click('#lgYes'); await p1.wait_for_timeout(800)
        print('overlay hidden', not await p1.is_visible('#loginOv'), 'DB keys', len(DB))
        # play a bit: set name & progress via state
        await p1.evaluate("(()=>{const S=__gh.S();S.name='노랑이';S.coinsTest=77;__gh.save()})()"); await p1.wait_for_timeout(3200)
        k=list(DB)[0]; print('saved has coinsTest', 'coinsTest' in DB[k]['s']['stringValue'])
        # device 2
        c2,p2,e2=await dev('B')
        await p2.fill('#lgName','봄이'); await p2.fill('#lgPin','1234'); await p2.click('#lgGo'); await p2.wait_for_timeout(800)
        print('dev2 loaded', await p2.evaluate("__gh.S().coinsTest"), await p2.evaluate("__gh.S().name"))
        # wrong pin on device 3
        c3,p3,e3=await dev('C')
        await p3.fill('#lgName','봄이'); await p3.fill('#lgPin','9999'); await p3.click('#lgGo'); await p3.wait_for_timeout(500)
        print('wrong pin msg', (await p3.inner_text('#lgMsg'))[:20])
        # reload dev2 -> auto login, no overlay
        await p2.reload(); await p2.wait_for_timeout(800); print('dev2 reload overlay', await p2.is_visible('#loginOv'))
        # logout
        await p2.click('#bookBtn') if await p2.locator('#bookBtn').is_visible() else None
        await p2.evaluate("document.getElementById('lgOut').click()"); await p2.evaluate("document.getElementById('lgOut').click()"); await p2.wait_for_timeout(1500)
        print('after logout overlay', await p2.is_visible('#loginOv'))
        print('errs',e1,e2,e3); await b.close()
asyncio.run(main())
