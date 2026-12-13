import asyncio,json,re,hashlib
from urllib.parse import urlparse,parse_qs
from playwright.async_api import async_playwright
U='http://localhost:8766/index.html'
DB={'saves':{},'board':{},'gifts':{}}
STRICT={'on':False}
MOVED='{"moved":1}'
async def handler(route):
    req=route.request;u=urlparse(req.url);q=parse_qs(u.query)
    m=re.search(r'/documents/(saves|board|gifts)(?:/([^/?]+))?$',u.path)
    if not m: return await route.fulfill(status=200,body='{}')
    col,id=m.groups();C=DB[col];J=lambda o,st=200:route.fulfill(status=st,content_type='application/json',body=json.dumps(o))
    name=lambda i:'projects/x/databases/(default)/documents/'+col+'/'+i
    if req.method=='GET':
        if id is None:
            if col=='saves': return await J({},403)
            return await J({'documents':[{'name':name(k),'fields':v} for k,v in C.items()]})
        if id in C: return await J({'name':name(id),'fields':C[id]})
        return await J({},404)
    if req.method=='DELETE':
        if 'currentDocument.exists' in q and id not in C: return await J({},404)
        C.pop(id,None); return await J({})
    f=json.loads(req.post_data)['fields']
    if col=='saves' and id in C and C[id]['s']['stringValue']==MOVED: return await J({},403)
    if col=='board' and STRICT['on'] and ('pd' in f or 'pm' in f): return await J({},403)
    if 'currentDocument.exists' in q and q['currentDocument.exists'][0]=='false' and id in C: return await J({},400)
    C[id]=f; return await J({'name':name(id),'fields':f})
DAY="(()=>{const D=Date,off=new D(2026,11,12,14,0).getTime()-D.now();class R extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=R})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        async def ctxpg():
            ctx=await b.new_context(viewport={'width':1180,'height':820}); await ctx.route('**/firestore.googleapis.com/**',handler); await ctx.add_init_script(DAY)
            async def hh(route):
                r=await route.fetch(); body=await r.text(); i=body.rfind('}',0,body.rfind('</script>')); body=body[:i]+';window.__t=c=>eval(c);'+body[i:]
                await route.fulfill(response=r,body=body)
            await ctx.route('**/index.html',hh)
            pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto(U); await pg.wait_for_timeout(400); return pg
        async def login(pg,name,pin,new=False):
            await pg.fill('#lgName',name); await pg.fill('#lgPin',pin); await pg.click('#lgGo'); await pg.wait_for_timeout(600)
            if new and await pg.locator('#lgYes').is_visible(): await pg.click('#lgYes'); await pg.wait_for_timeout(600)
            return await pg.inner_text('#lgMsg')
        async def tobreed(pg,extra):
            await pg.evaluate("__t(`S.step='done';startBreed(0)`)"); await pg.wait_for_timeout(200)
            await pg.click('[data-b=pickM][data-v="0"]'); await pg.wait_for_timeout(300)
            await pg.evaluate("__t(`S.B.intro=0;for(let i=0;i<"+str(extra)+";i++)S.B.geckos.push(newG({id:S.B.seq++,name:'선물이'+i,g:{a:2},sex:'m'}));save();view();cloudWrite()`)"); await pg.wait_for_timeout(600)
        print('-- create 봄이, 사랑이')
        p1=await ctxpg(); print(' 봄이 new msg:', (await login(p1,'봄이','1111',True))[:10]); await tobreed(p1,3)
        p2=await ctxpg(); await login(p2,'사랑이','2222',True); await tobreed(p2,0)
        print(' board names', sorted(v['n']['stringValue'] for v in DB['board'].values()))
        async def send(pg,name,to):
            gid=await pg.evaluate(f"__t(`S.B.geckos.find(g=>g.name==='{name}').id`)")
            await pg.evaluate(f"__t(`BA.gift('{gid}')`)"); await pg.wait_for_timeout(600)
            await pg.locator('.gfl button',has_text=to).click(); await pg.wait_for_timeout(200)
            await pg.click('[data-m=gfgo]'); await pg.wait_for_timeout(600)
            await pg.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await pg.wait_for_timeout(200)
        cnt=lambda pg: pg.evaluate("__t(`S.B.geckos.length`)")
        print('-- accept')
        await send(p1,'선물이0','사랑이'); n2=await cnt(p2)
        await p2.evaluate("__t(`giftPoll()`)"); await p2.wait_for_timeout(700)
        print(' ask:', (await p2.inner_text('#mgov')).replace('\n',' ')[:90])
        bb=await p2.locator('#mgov .mgbox').bounding_box(); await p2.screenshot(path='/home/claude/quiz/gask.png',clip=bb)
        await p2.click('[data-m=gacc]'); await p2.wait_for_timeout(600); print(' after:', (await p2.inner_text('#mgov')).replace('\n',' ')[:50], n2,'->',await cnt(p2))
        await p2.click('[data-m=gnext]'); await p2.wait_for_timeout(500)
        print('-- decline')
        await send(p1,'선물이1','사랑이'); n1=await cnt(p1)
        await p2.evaluate("__t(`gWait='';giftPoll()`)"); await p2.wait_for_timeout(700)
        await p2.click('[data-m=gdec]'); await p2.wait_for_timeout(600); print(' dec:', (await p2.inner_text('#mgov')).replace('\n',' ')[:50])
        await p2.click('[data-m=gnext]'); await p2.wait_for_timeout(400)
        await p1.evaluate("__t(`giftPoll()`)"); await p1.wait_for_timeout(800); print(' back:', (await p1.inner_text('#mgov')).replace('\n',' ')[:70], n1,'->',await cnt(p1))
        await p1.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await p1.wait_for_timeout(200)
        print('-- recall')
        await send(p1,'선물이2','사랑이'); n1=await cnt(p1)
        await p1.evaluate("__t(`gStat()`)"); await p1.wait_for_timeout(700)
        print(' stat:', (await p1.inner_text('#mgov')).replace('\n',' / ')[:260])
        await p1.click('[data-m=grec]'); await p1.wait_for_timeout(700); print(' rec:', (await p1.inner_text('#mgov')).replace('\n',' ')[:50], n1,'->',await cnt(p1))
        await p1.click('[data-m=gstat]'); await p1.wait_for_timeout(700)
        bb=await p1.locator('#mgov .mgbox').bounding_box(); await p1.screenshot(path='/home/claude/quiz/gstat.png',clip=bb)
        print(' stat2:', (await p1.inner_text('#mgov')).replace('\n',' / ')[:300])
        await p1.evaluate("document.querySelector('#mgov [data-m=close]').click()")
        print('-- pending + admin view')
        await p1.evaluate("__t(`S.B.geckos.push(newG({id:S.B.seq++,name:'선물이9',g:{a:2},sex:'f'}));save()`)")
        await send(p1,'선물이9','사랑이')
        import hashlib
        aid=hashlib.sha256('geckohouse|아빠|1234'.encode()).hexdigest(); DB['saves'][aid]={'s':{'stringValue':json.dumps({'step':'start','at':'kid'})},'t':{'integerValue':'1'}}
        p3=await ctxpg(); await login(p3,'아빠','1234'); await p3.wait_for_timeout(500)
        await p3.click('#gsBtn2'); await p3.wait_for_timeout(1200)
        print(' all:', (await p3.inner_text('#mgov')).replace('\n',' / ')[:600])
        bb=await p3.locator('#mgov .mgbox').bounding_box(); await p3.screenshot(path='/home/claude/quiz/gall.png',clip=bb)
        await p3.click('[data-m=gstat]'); await p3.wait_for_timeout(800); print(' own has all-btn:', await p3.locator('[data-m=gall]').count())
        await p3.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await p3.wait_for_timeout(200)
        await p3.click('#admBtn'); await p3.wait_for_timeout(1000); print(' adm has all-btn:', await p3.locator('#mgov [data-m=gall]').count())
        for W in (390,):
            await p3.set_viewport_size({'width':W,'height':844}); await p3.click('#mgov [data-m=gall]'); await p3.wait_for_timeout(1000)
            await p3.screenshot(path='/home/claude/quiz/gall_phone.png')
        print(' gifts left', len(DB['gifts']))
        print('errs',errs); await b.close()
asyncio.run(main())
