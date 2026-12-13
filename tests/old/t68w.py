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
        p1=await ctxpg(); print(' 봄이 new msg:', await login(p1,'봄이','1111',True)); await tobreed(p1,2)
        p2=await ctxpg(); await login(p2,'사랑이','2222',True); await tobreed(p2,0)
        await p2.set_viewport_size({'width':390,'height':844}); await p2.evaluate('scrollTo(0,0)'); await p2.wait_for_timeout(300)
        await p2.screenshot(path='/home/claude/quiz/hdr_login.png',clip={'x':0,'y':0,'width':390,'height':330})
        await p2.click('#gsBtn2'); await p2.wait_for_timeout(500); print(' gs opens:', await p2.locator('#mgov .mgbox h3').first.inner_text())
        await p2.locator('#mgov .mgbox').screenshot(path='/home/claude/quiz/gs_box.png')
        await p2.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await p2.wait_for_timeout(300)
        await p2.click('#meBtn'); await p2.wait_for_timeout(500); print(' me opens:', await p2.locator('#pw0').count())
        await p2.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await p2.wait_for_timeout(300)
        await p2.set_viewport_size({'width':1194,'height':834})
        print(' board names', sorted(v['n']['stringValue'] for v in DB['board'].values()))
        print('-- gift')
        gid=await p1.evaluate("__t(`S.B.geckos.find(g=>g.name==='선물이0').id`)"); n0=await p1.evaluate("__t(`S.B.geckos.length`)")
        await p1.evaluate(f"__t(`BA.open('{gid}');renderBreed()`)"); await p1.wait_for_timeout(300)
        print(' gift btn', await p1.locator('[data-b=gift]').count())
        await p1.evaluate("__t(`document.querySelector('[data-b=gift]').click()`)"); await p1.wait_for_timeout(600)
        print(' recipients', await p1.locator('.gfl button').all_inner_texts())
        await p1.locator('.gfl button',has_text='사랑이').click(); await p1.wait_for_timeout(300)
        await p1.click('[data-m=gfgo]'); await p1.wait_for_timeout(700)
        print(' sender box:', (await p1.inner_text('#mgov')).replace('\n',' ')[:80], '| geckos',n0,'->',await p1.evaluate("__t(`S.B.geckos.length`)"),'| gifts in db',len(DB['gifts']))
        await p1.evaluate("__t(`(document.querySelector('#mgov [data-m=close]')||document.body).click()`)")
        m0=await p2.evaluate("__t(`S.B.geckos.length`)"); await p2.evaluate("__t(`giftPoll()`)"); await p2.wait_for_timeout(800)
        print(' recv:', (await p2.inner_text('#mgov')).replace('\n',' ')[:90], '| geckos',m0,'->',await p2.evaluate("__t(`S.B.geckos.length`)"),'| gifts left',len(DB['gifts']))
        await p2.locator('#mgov').screenshot(path='/home/claude/gift.png')
        await p2.evaluate("__t(`(document.querySelector('#mgov [data-m=close]')||document.body).click()`)")
        print('-- play time & admin')
        await p1.evaluate("__t(`S.play={day:dayK(),ms:7*60e3};boardPush(curL.id,1)`)"); await p1.wait_for_timeout(400)
        aid=hashlib.sha256('geckohouse|아빠|1234'.encode()).hexdigest(); DB['saves'][aid]={'s':{'stringValue':json.dumps({'step':'start','at':'kid'})},'t':{'integerValue':'1'}}
        p3=await ctxpg(); await login(p3,'아빠','1234')
        for W in (390,1194):
            await p3.set_viewport_size({'width':W,'height':844}); await p3.evaluate("__t(`S.step='done';startBreed(0)`)"); await p3.evaluate('scrollTo(0,0)'); await p3.wait_for_timeout(400)
            await p3.screenshot(path='/home/claude/quiz/hdr_adm_%d.png'%W,clip={'x':0,'y':0,'width':W,'height':330})
        print(' adm btn visible', await p3.locator('#admBtn').is_visible(), '| out:', await p3.inner_text('#outBtn'), '| kid admBtn', await p1.locator('#admBtn').is_visible())
        await p3.click('#admBtn'); await p3.wait_for_timeout(600); print(' adm:', (await p3.inner_text('.adm')).replace('\n',' / '))
        await p3.locator('#mgov .mgbox').screenshot(path='/home/claude/adm.png')
        print('-- password change')
        old=hashlib.sha256('geckohouse|봄이|1111'.encode()).hexdigest()
        await p1.evaluate("__t(`pwOpen()`)"); await p1.wait_for_timeout(200)
        await p1.fill('#pw0','1111'); await p1.fill('#pw1','3333'); await p1.fill('#pw2','3333'); await p1.click('[data-m=pwgo]'); await p1.wait_for_timeout(1200)
        print(' pw box:', (await p1.inner_text('#mgov')).replace('\n',' ')[:60], '| old doc', DB['saves'][old]['s']['stringValue'][:15])
        print(' board names', sorted(v['n']['stringValue'] for v in DB['board'].values()))
        gk=await p1.evaluate("__t(`S.B.geckos.length`)")
        p4=await ctxpg(); print(' old pin login:', await login(p4,'봄이','1111'))
        print(' new pin login:', await login(p4,'봄이','3333'), '| geckos', await p4.evaluate("__t(`S.B&&S.B.geckos.length`)"), 'expected', gk)
        print('-- rename')
        await p4.evaluate("__t(`pwOpen()`)"); await p4.wait_for_timeout(200)
        await p4.fill('#pw0','3333'); await p4.fill('#pwN','사랑이'); await p4.click('[data-m=pwgo]'); await p4.wait_for_timeout(800)
        print(' dup:', await p4.inner_text('#pwMsg'))
        await p4.fill('#pwN','봄봄'); await p4.click('[data-m=pwgo]'); await p4.wait_for_timeout(1200)
        print(' box:', (await p4.inner_text('#mgov')).replace('\n',' ')[:70], '| out:', await p4.inner_text('#outBtn'))
        print(' board names', sorted(v['n']['stringValue'] for v in DB['board'].values() if v['n']['stringValue']))
        p5=await ctxpg(); print(' old name login:', await login(p5,'봄이','3333')); print(' new name login:', await login(p5,'봄봄','3333'), '| geckos', await p5.evaluate("__t(`S.B&&S.B.geckos.length`)"))
        print('-- admin hide')
        await p3.evaluate("document.querySelector('#mgov [data-m=close]').click()"); await p3.wait_for_timeout(300)
        await p3.click('#admBtn'); await p3.wait_for_timeout(700)
        print(' hide buttons', await p3.locator('[data-m=admoff]').count())
        await p3.locator('.admr',has_text='사랑이').locator('[data-m=admoff]').click(); await p3.wait_for_timeout(200)
        await p3.click('[data-m=admoff2]'); await p3.wait_for_timeout(900)
        print(' list:', (await p3.inner_text('#mgov')).replace('\n',' / ')[:260])
        bb=await p3.locator('#mgov .mgbox').bounding_box(); await p3.screenshot(path='/home/claude/quiz/adm3.png',clip=bb)
        p6=await ctxpg(); print(' hidden login:', await login(p6,'사랑이','2222'))
        await p5.click('#rankBtn'); await p5.wait_for_timeout(600); print(' rank names:', await p5.locator('.rkid').all_inner_texts()); await p5.evaluate("document.querySelector('#mgov [data-m=close]').click()")
        await p3.click('[data-m=admon]'); await p3.wait_for_timeout(900)
        print(' after on, hidden section:', await p3.locator('.admr.off').count())
        print(' relogin:', await login(p6,'사랑이','2222'), await p6.evaluate("__t(`!!curL`)"))
        print('-- quick id remove')
        await p5.evaluate("__t(`leave(curL)`)") ; await p5.wait_for_timeout(400)
        print(' ids', await p5.locator('.lgid').all_inner_texts())
        await p5.locator('.lgx').first.click(); await p5.wait_for_timeout(200)
        print(' ids after', await p5.locator('.lgid').all_inner_texts())
        print('errs',errs); await b.close()
asyncio.run(main())
