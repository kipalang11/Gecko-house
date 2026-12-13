import asyncio,json,re
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html'
DB={}; BD={}
async def handler(route):
    req=route.request; url=req.url
    m=re.search(r'/(saves|board)/([0-9a-f]{64})',url)
    if m:
        col,id=m.groups(); store=DB if col=='saves' else BD
        if req.method=='GET':
            if id in store: await route.fulfill(status=200,content_type='application/json',body=json.dumps({'fields':store[id]}))
            else: await route.fulfill(status=404,body='{}')
        else:
            store[id]=json.loads(req.post_data)['fields']; await route.fulfill(status=200,content_type='application/json',body='{}')
    elif '/documents/board' in url:
        await route.fulfill(status=200,content_type='application/json',body=json.dumps({'documents':[{'name':k,'fields':v} for k,v in BD.items()]}))
    else: await route.fulfill(status=404,body='{}')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def user(name,pin,setup):
            ctx=await b.new_context(viewport={'width':1180,'height':820}); await ctx.route('**/firestore.googleapis.com/**',handler); pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto(U); await pg.wait_for_timeout(400)
            await pg.fill('#lgName',name); await pg.fill('#lgPin',pin); await pg.click('#lgGo'); await pg.wait_for_timeout(400); await pg.click('#lgYes'); await pg.wait_for_timeout(500)
            await pg.evaluate(setup); await pg.wait_for_timeout(3500); return ctx,pg,errs
        setupA="(()=>{const S=__gh.S();S.at='breed';S.step='done';S.B={geckos:[{},{},{}],dex:['normal','hypo','albino','raptor','star'],tankN:2,eggs:[],coins:5,cap:8};__gh.save()})()"
        setupB="(()=>{const S=__gh.S();S.at='breed';S.step='done';S.B={geckos:[{}],dex:['normal','snow','supersnow'],tankN:1,eggs:[],coins:5,cap:4};__gh.save()})()"
        c1,p1,e1=await user('봄이','1111',setupA)
        # login-only check: re-login fresh ctx without actions
        BD.clear()
        ctx=await b.new_context(); await ctx.route('**/firestore.googleapis.com/**',handler); pg=await ctx.new_page(); await pg.goto(U); await pg.wait_for_timeout(300)
        await pg.fill('#lgName','봄이'); await pg.fill('#lgPin','1111'); await pg.click('#lgGo'); await pg.wait_for_timeout(1200)
        print('login-only board', [v['n']['stringValue']+':'+v['d']['integerValue'] for v in BD.values()])
        c2,p2,e2=await user('사랑이','2222',setupB)
        print('board docs',len(BD),[v['n']['stringValue']+':'+v['d']['integerValue'] for v in BD.values()])
        await p2.reload(); await p2.wait_for_timeout(600)
        await p2.click('#rankBtn'); await p2.wait_for_timeout(600)
        print((await p2.inner_text('.rk'))[:200].replace('\n',' | '))
        await p2.screenshot(path='/home/claude/rank.png')
        await p2.click('[data-m=rk][data-v="0"]'); await p2.wait_for_timeout(300)
        await p2.screenshot(path='/home/claude/rank_det.png')
        print('errs',e1,e2); await b.close()
asyncio.run(main())
