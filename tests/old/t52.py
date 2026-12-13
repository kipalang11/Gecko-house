import asyncio,json,re
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html'
DB={}
async def handler(route):
    req=route.request; m=re.search(r'/(saves|board)/([0-9a-f]{64})',req.url)
    if not m: return await route.fulfill(status=200,content_type='application/json',body='{}')
    col,id=m.groups()
    if col=='board': return await route.fulfill(status=200,body='{}')
    if req.method=='GET':
        if id in DB: await route.fulfill(status=200,content_type='application/json',body=json.dumps({'fields':DB[id]}))
        else: await route.fulfill(status=404,body='{}')
    else: DB[id]=json.loads(req.post_data)['fields']; await route.fulfill(status=200,body='{}')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def sess(name,pin,new):
            ctx=await b.new_context(); await ctx.route('**/firestore.googleapis.com/**',handler)
            await ctx.add_init_script("(()=>{const D=Date,off=new D(2026,11,12,23,30).getTime()-D.now();class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()")
            pg=await ctx.new_page(); await pg.goto(U); await pg.wait_for_timeout(400)
            await pg.fill('#lgName',name); await pg.fill('#lgPin',pin); await pg.click('#lgGo'); await pg.wait_for_timeout(500)
            if new and await pg.locator('#lgYes').is_visible(): await pg.click('#lgYes'); await pg.wait_for_timeout(500)
            msg=await pg.inner_text('#lgMsg'); lock=await pg.locator('#vLock').is_visible() if await pg.locator('#vLock').count() else None
            return msg,lock,await pg.locator('#loginOv').is_visible()
        # seed 아빠 account (create via direct DB by temporarily allowing? -> create with other name first not possible). Use different approach: create 아빠 doc directly
        import hashlib
        aid=hashlib.sha256('geckohouse|아빠|1234'.encode()).hexdigest()
        DB[aid]={'s':{'stringValue':json.dumps({'step':'start','at':'kid'})},'t':{'integerValue':'1'}}
        print('아빠 login:', await sess('아빠','1234',False))
        print('봄이 new:', await sess('봄이','1111',True))
        print('아빠 new pin:', await sess('아빠','9999',True))
        await b.close()
asyncio.run(main())
